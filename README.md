# Bilingual intent chatbot

Two pieces of NLP work: an intent-based chatbot and a set of review-sentiment notebooks.

## `chatbot/`

| Path | What it is |
| --- | --- |
| `chatbot.ipynb` | The chatbot: loads the intent files, trains a model, answers from the matched intent |
| `intents.json` | English intents, patterns and responses |
| `intents_arabic.json` | The same intents in Arabic, so the bot can answer in either language |
| `chat_model/` | The saved model files |
| `RA_lr.png` | A plot from the training run |

## The bot answering

![A real session with the bot](docs/media/chat-session-2023-08-22.png)

A session captured on 22 August 2023 and kept in the repository as `chatbot/test.png`, cropped here to the transcript. Each message is matched against the intent patterns, and the reply comes from that intent's own response list; when nothing matches closely enough the bot says it does not understand instead of guessing. The model, tokenizer and label encoder it loads are the files in `chatbot/`.

## `reviews_analysis/`

| Path | What it is |
| --- | --- |
| `RA.ipynb`, `Copy of RA.ipynb` | Review sentiment analysis |
| `RA_lr.ipynb` | The same with a logistic-regression model |
| `amazon-reviews-bidirectional-lstm.ipynb` | Amazon reviews classified with a bidirectional LSTM |

The notebooks expect their data locally, so open them next to the dataset they name.

## Author

Developed by

* Elsayed Elmandoh - NLP/LLM Engineer - [elsayedelmandoh.github.io](https://elsayedelmandoh.github.io/)
