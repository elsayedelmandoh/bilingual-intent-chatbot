# Chatbot runtime

The CLI and Flask server share a single `Chatbot` class. It locates `chatbot/` relative to its source file and loads `chat_model/` with Keras 2 (`compile=False`). The original notebook and legacy pickles are preserved for reference. `inference_metadata.json` holds the fitted tokenizer configuration and the label encoder's ordered classes, exported as JSON from those artifacts. The tokenizer vocabulary was also checked by refitting the notebook's tokenizer on the existing English patterns. The application never opens the pickles.

## English

The saved model takes 20-token sequences (pre-padding, post-truncation, as in the notebook) and predicts one of 17 classes. The English path first checks similarity to known questions. It replies only when the best match scores at least 75/100, the classifier's top output is at least 0.60, and the matching pattern belongs to the predicted class. It returns the first authored reply for that intent so examples are repeatable. The threshold is a heuristic and the model score is not a calibrated confidence estimate.

## Arabic

The Arabic file contains question/reply pairs rather than training data. The matcher keeps each question with its own answer, including rows with repeated labels. It normalizes common letter variants, diacritics, punctuation and whitespace. An exact normalized match wins; otherwise a full-string similarity of at least 85/100 and a margin of at least 7 points over the next pair are required. It does not call the English model to guess an Arabic intent.

## Web demo

The page keeps its transcript in memory until it is reloaded. The `POST /api/chat` endpoint accepts `{ "message": "Hello" }` and returns `text`, `language`, `intent` (null for fallbacks) and `method`. A request needs a non-blank message of at most 500 characters. Flask's built-in server is for local use, not for deployment on a public interface.
