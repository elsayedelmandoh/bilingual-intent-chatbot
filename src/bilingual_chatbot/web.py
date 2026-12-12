"""Flask app for the local browser demo."""

from dataclasses import asdict

from flask import Flask, jsonify, render_template, request

from .engine import MAX_MESSAGE, Chatbot


def create_app(bot: Chatbot | None = None) -> Flask:
    app = Flask(__name__)
    app.config["MAX_CONTENT_LENGTH"] = 16 * 1024
    bot = bot if bot is not None else Chatbot()

    @app.get("/")
    def index():
        return render_template("index.html", max_message=MAX_MESSAGE)

    @app.post("/api/chat")
    def chat():
        data = request.get_json(silent=True)
        if not isinstance(data, dict) or not isinstance(data.get("message"), str):
            return jsonify(error="Send a JSON object with a message string."), 400
        try:
            return jsonify(asdict(bot.reply(data["message"])))
        except ValueError as exc:
            return jsonify(error=str(exc)), 400

    @app.errorhandler(413)
    def too_large(_error):
        return jsonify(error="The request is too large."), 413

    return app
