# elsny3ya

Two pieces of NLP work: an intent-based chatbot and a set of review-sentiment notebooks.

## `chatbot/`

| Path | What it is |
| --- | --- |
| `chatbot.ipynb` | The chatbot: loads the intent files, trains a model, answers from the matched intent |
| `intents.json` | English intents, patterns and responses |
| `intents_arabic.json` | The same intents in Arabic, so the bot can answer in either language |
| `chat_model/` | The saved model files |
| `RA_lr.png` | A plot from the training run |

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
