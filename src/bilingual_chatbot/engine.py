"""Use the SavedModel for English and the authored prompt/reply pairs for Arabic."""

import json
import unicodedata
from dataclasses import dataclass
from pathlib import Path

from rapidfuzz import fuzz
from tensorflow import keras
from tensorflow.keras.preprocessing.text import tokenizer_from_json

ASSETS = Path(__file__).resolve().parents[2] / "chatbot"
MAX_MESSAGE = 500
FALLBACKS = {
    "en": "I don't have a matching answer. Try asking about a service listed in the examples.",
    "ar": "لم أجد إجابة مناسبة. جرّب سؤالًا آخر من الأمثلة.",
}
ARABIC_FOLDS = str.maketrans("أإآٱىی", "اااايي", "ـ")


@dataclass(frozen=True)
class Reply:
    text: str
    language: str
    intent: str | None = None
    method: str = "fallback"


@dataclass(frozen=True)
class Pattern:
    text: str
    intent: str
    reply: str


def normalize(text: str) -> str:
    text = unicodedata.normalize("NFKC", text).casefold().translate(ARABIC_FOLDS)
    text = "".join(c for c in text if not unicodedata.category(c).startswith("M"))
    return " ".join("".join(c if c.isalnum() else " " for c in text).split())


def read_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


class Chatbot:
    def __init__(self, assets: Path = ASSETS):
        english = read_json(assets / "intents.json")["intents"]
        arabic = read_json(assets / "intents_arabic.json")["intents"]
        metadata = read_json(assets / "inference_metadata.json")
        self.labels = metadata["labels"]
        self.sequence_length = metadata["sequence_length"]
        self.tokenizer = tokenizer_from_json(json.dumps(metadata["tokenizer"]))
        self.model = keras.models.load_model(str(assets / "chat_model"), compile=False)
        if (
            self.model.input_shape[-1] != self.sequence_length
            or self.model.output_shape[-1] != len(self.labels)
            or set(self.labels) != {row["tag"] for row in english}
        ):
            raise ValueError("Model, inference metadata and English intents do not match")
        self.english = [
            Pattern(normalize(prompt), row["tag"], row["responses"][0])
            for row in english
            for prompt in row["patterns"]
        ]
        self.arabic = [
            Pattern(normalize(prompt), row["tag"], reply)
            for row in arabic
            for prompt, reply in zip(row["patterns"], row["responses"], strict=True)
        ]

    def reply(self, message: str) -> Reply:
        if not message.strip() or len(message) > MAX_MESSAGE:
            raise ValueError(f"Enter a message of 1 to {MAX_MESSAGE} characters.")
        language = "ar" if any(c.isalpha() and "ARABIC" in unicodedata.name(c, "") for c in message) else "en"
        query = normalize(message)
        fallback = Reply(FALLBACKS[language], language)
        if not query:
            return fallback

        if language == "ar":
            matches = sorted(self.arabic, key=lambda row: fuzz.ratio(query, row.text), reverse=True)
            first, second = matches[:2]
            score = fuzz.ratio(query, first.text)
            if score == 100 or (score >= 85 and score - fuzz.ratio(query, second.text) >= 7):
                return Reply(first.reply, language, first.intent, "arabic_patterns")
            return fallback

        # Require similarity to a known prompt before trusting the model's softmax.
        # The model can otherwise score unrelated input confidently.
        candidates = [(fuzz.ratio(query, row.text), row) for row in self.english]
        best_score = max(score for score, _ in candidates)
        if best_score < 75:
            return fallback
        sequence = self.tokenizer.texts_to_sequences([message])[0]
        if not sequence or all(index == self.tokenizer.word_index[self.tokenizer.oov_token] for index in sequence):
            return fallback
        tokens = keras.utils.pad_sequences([sequence], maxlen=self.sequence_length, truncating="post")
        probabilities = self.model(tokens, training=False).numpy()[0]
        label_index = int(probabilities.argmax())
        intent = self.labels[label_index]
        if probabilities[label_index] >= 0.60:
            allowed = [row for score, row in candidates if row.intent == intent and score == best_score]
            if allowed:
                return Reply(allowed[0].reply, language, intent, "keras_model")
        return fallback
