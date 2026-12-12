import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

from src.bilingual_chatbot.engine import ASSETS, FALLBACKS, Chatbot, Reply
from src.bilingual_chatbot.web import create_app


@pytest.fixture(scope="module")
def bot():
    return Chatbot()


def test_saved_model_classifies_an_english_variant(bot):
    assert bot.reply("I need help") == Reply(
        "Tell me how can assist you", "en", "help", "keras_model"
    )


def test_arabic_variant_uses_the_relevant_paired_response(bot):
    result = bot.reply("كيف أُصلح تسربًا في الأنابيب النحاسية؟")
    assert result == Reply(
        "قم بتنظيف المنطقة المتضررة واستخدم شريط الإصلاح الخاص بالأنابيب النحاسية.",
        "ar", "plumbing", "arabic_patterns",
    )


def test_all_authored_arabic_pairs_are_preserved(bot):
    rows = json.loads((ASSETS / "intents_arabic.json").read_text(encoding="utf-8"))["intents"]
    for row in rows:
        for prompt, response in zip(row["patterns"], row["responses"], strict=True):
            assert bot.reply(prompt) == Reply(response, "ar", row["tag"], "arabic_patterns")


@pytest.mark.parametrize("text,language", [("What is the capital of Japan?", "en"), ("كم عدد أقمار زحل؟", "ar")])
def test_out_of_scope_uses_localized_fallback(bot, text, language):
    assert bot.reply(text) == Reply(FALLBACKS[language], language)


def test_web_routes_use_shared_chatbot(bot):
    client = create_app(bot).test_client()
    assert b"Bilingual intent chatbot" in client.get("/").data
    reply = client.post("/api/chat", json={"message": "Hello"})
    assert reply.status_code == 200
    assert reply.get_json() == {"text": "Hi :)", "language": "en", "intent": "greeting", "method": "keras_model"}


@pytest.mark.parametrize("data", [[], {"message": 1}, {"message": " "}, {"message": "x" * 501}])
def test_web_rejects_invalid_messages(bot, data):
    reply = create_app(bot).test_client().post("/api/chat", json=data)
    assert reply.status_code == 400
    assert "error" in reply.get_json()


def test_cli_runs_from_outside_repo(tmp_path):
    launcher = Path(__file__).resolve().parents[1] / "chatbot" / "main.py"
    result = subprocess.run(
        [sys.executable, str(launcher), "--message", "Hello"],
        cwd=tmp_path, env={**os.environ, "PYTHONIOENCODING": "utf-8"},
        text=True, capture_output=True, check=True, timeout=30,
    )
    assert result.stdout.strip() == "Hi :)"


def test_identity_response_uses_current_project_name(bot):
    assert bot.reply("Who are you?").text == "I'm a bilingual chatbot for service and repair questions."
    assert bot.reply("What is your name?").text == "I'm the Bilingual intent chatbot."
