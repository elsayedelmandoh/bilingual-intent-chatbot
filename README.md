# Bilingual intent chatbot

This is a local chatbot for a small set of service and repair questions. You can run it in a browser or a terminal without API keys, retraining, or downloading a model. The repository also preserves the original review-sentiment experiments.

- [Overview](#overview)
- [Key Features](#key-features)
- [Setup](#setup)
- [Results](#results)
- [Data](#data)
- [Licence](#licence)
- [Contributing](#contributing)
- [Author](#author)

## Demo

Also on YouTube: [Bilingual intent chatbot — a 23-second demo](https://youtu.be/vHYOBrlYdu8).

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

The [browser demo on Hugging Face](https://huggingface.co/spaces/elsayedelmandoh/bilingual-intent-chatbot)
runs the model in the page itself: TensorFlow.js loads the classifier exported from
`chatbot/chat_model/`, English questions go through the prompt-match gate and the model,
and Arabic questions are matched against the Arabic pairs in `chatbot/intents_arabic.json`.
Inference happens in the browser, with no server, no API key and no GPU. You can also run it
locally with the commands below.

![The browser demo answering an Arabic question about pipes: intent plumbing, confidence 100%, matched against the Arabic examples](docs/assets/browser-demo-arabic.png)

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

The same three messages through the CLI on this checkout, with the versions pinned in
`requirements.txt` (TensorFlow 2.15.1, Python 3.10):

```
$ python -m src.bilingual_chatbot cli --message "I need help"
Tell me how can assist you
$ python -m src.bilingual_chatbot cli --message "كيف أُصلح تسربًا في الأنابيب النحاسية؟"
قم بتنظيف المنطقة المتضررة واستخدم شريط الإصلاح الخاص بالأنابيب النحاسية.
$ python -m src.bilingual_chatbot cli --message "What is the capital of Japan?"
I don't have a matching answer. Try asking about a service listed in the examples.
```

The test suite on the same checkout: `12 passed in 4.32s`.

### Screen recording

[![Watch the 23-second bilingual chatbot demo](docs/media/demo-poster.png)](docs/media/demo.mp4)

[Watch or download the MP4](docs/media/demo.mp4). The recording shows the local browser UI started with `python -m src.bilingual_chatbot web --port 8103`.

Kaggle notebook: https://www.kaggle.com/code/elsayedelmandoh/bilingual-intent-bot-routing-english-arabic - the English classifier and the Arabic matching rule scored on held-out prompts, with the app's similarity gate and probability floor applied end to end, run on Kaggle.

## Data

The chatbot needs nothing downloaded: `chatbot/intents.json`, `chatbot/intents_arabic.json`
and the SavedModel in `chatbot/chat_model/` are all in the repository, and the app reads
them from there.

The review-sentiment notebooks are the exception. No review dataset ships in this
repository and the notebooks do not record where theirs came from. `RA.ipynb` and
`RA_lr.ipynb` read `/data/train_data/train.csv` and `/data/test_data/test.csv`, and the
bidirectional-LSTM notebook reads `../input/amazonn-reviews/Amazon_review.csv`, the Kaggle
input path for an Amazon reviews dataset. Their accuracy figures cannot be reproduced from
this repository alone: you need a labelled review dataset with the same columns, and those
numbers belong to the dataset they were run on, not to the chatbot.

## Licence

This repository is MIT licensed; see [LICENSE](LICENSE).

The runtime depends on [TensorFlow](https://www.tensorflow.org/) and
[Keras](https://keras.io/) (Apache-2.0), [Flask](https://flask.palletsprojects.com/)
(BSD-3-Clause) and [RapidFuzz](https://github.com/rapidfuzz/RapidFuzz) (MIT). The
`chat_model/` SavedModel was trained here from `intents.json`; the Arabic file is
hand-written question and reply pairs.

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
| `docs/assets/browser-demo-arabic.png` | Screenshot of the browser demo answering an Arabic question |

The sentiment notebooks expect their datasets locally and are separate from the chatbot
setup. See the [runtime notes](docs/runtime.md) before changing the model or intent data.

## Author

[Elsayed Elmandoh](https://elsayedelmandoh.github.io/), NLP/LLM Engineer.
