# Bilingual intent chatbot

A 23-second screen capture of the bot answering in English and Arabic: https://youtu.be/vHYOBrlYdu8 (also committed as `docs/media/demo.mp4`).

This is a local chatbot for a small set of service and repair questions. You can run it in a browser or a terminal without API keys, retraining, or downloading a model. The repository also preserves the original review-sentiment experiments.

- [Overview](#overview)
- [Key Features](#key-features)
- [Setup](#setup)
- [Results](#results)
- [Contributing](#contributing)
- [Author](#author)

## Overview

The [bundled Keras SavedModel](chatbot/chat_model/) was **trained only on English**. It classifies English messages resembling the training prompts and returns a canned response for the predicted intent. **Arabic is pattern-only**: it matches against `intents_arabic.json` and returns the response paired with the matched question. A message containing Arabic letters takes the Arabic path. If no match qualifies, the chatbot replies in the detected language instead of guessing. It is an intent demo, not a general assistant or a substitute for professional repair advice.

## Key Features

- One shared chatbot engine, with an interactive CLI and a local browser UI.
- Right-to-left Arabic messages in the browser; each reply shows how it was matched.
- CPU inference from repository-relative files, with no pickle deserialization in the app.
- Original chatbot and review-sentiment notebooks kept alongside the runnable demo.

## Setup

Verified on Linux x86-64 with Python 3.10. Use Python 3.10 or 3.11 on a platform with a `tensorflow-cpu` 2.15.1 wheel. On Windows, use WSL2 to run the commands below. This project needs Keras 2 to load the original SavedModel directory.

```sh
git clone https://github.com/elsayedelmandoh/bilingual-intent-chatbot.git
cd bilingual-intent-chatbot
python3.10 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

The [Hugging Face Space](https://huggingface.co/spaces/elsayedelmandoh/bilingual-intent-chatbot) is a placeholder and does not run the chatbot. To use the chatbot, run it locally.

Start the web UI and open `http://127.0.0.1:8000`. The development server listens only on the local machine.

```sh
python -m src.bilingual_chatbot web
```

Or use the terminal (`/quit` to exit), or send one message:

```sh
python -m src.bilingual_chatbot cli
python -m src.bilingual_chatbot cli --message "I need help"
python -m src.bilingual_chatbot cli --message "كيف أُصلح تسربًا في الأنابيب النحاسية؟"
```

## Results

![Live web session showing an English model reply, an Arabic pattern reply, and an out-of-scope fallback](docs/images/chat-session.png)

Captured from the running web UI. The prompts were `I need help`, `كيف أُصلح تسربًا في الأنابيب النحاسية؟`, and `What is the capital of Japan?`. The last prompt returned the fallback. This is a sample session, not an accuracy benchmark. The [2023 notebook transcript](docs/media/chat-session-2023-08-22.png) is kept for reference.

### Screen recording

[![Watch the 23-second bilingual chatbot demo](docs/media/demo-poster.png)](docs/media/demo.mp4)

[Watch or download the MP4](docs/media/demo.mp4). The recording shows the local browser UI started with `python -m src.bilingual_chatbot web --port 8103`.

## Contributing

Run tests before changing the engine or intent files:

```sh
python -m pip install -r requirements-dev.txt
python -m pytest -q
```

| Path | Contents |
| --- | --- |
| `src/bilingual_chatbot/` | Shared inference engine, CLI, Flask app and browser assets |
| `chatbot/chat_model/`, `chatbot/inference_metadata.json` | Original SavedModel and its matching tokenizer, class order and sequence length |
| `chatbot/intents.json`, `chatbot/intents_arabic.json` | Curated English and Arabic prompts and replies |
| `chatbot/chatbot.ipynb`, `chatbot/RA_lr.png` | Original training notebook and archived plot |
| `reviews_analysis/RA.ipynb`, `reviews_analysis/Copy of RA.ipynb` | Review sentiment experiments |
| `reviews_analysis/RA_lr.ipynb` | Logistic-regression sentiment notebook |
| `reviews_analysis/amazon-reviews-bidirectional-lstm.ipynb` | Bidirectional LSTM sentiment notebook |

The sentiment notebooks expect their datasets locally and are separate from the chatbot setup. See the [runtime notes](docs/runtime.md) before changing the model or intent data.

## Author

[Elsayed Elmandoh](https://elsayedelmandoh.github.io/), NLP/LLM Engineer.
