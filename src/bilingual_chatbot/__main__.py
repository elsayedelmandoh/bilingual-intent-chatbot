"""Command-line and local web entry points."""

import argparse

from .engine import Chatbot


def main() -> int:
    parser = argparse.ArgumentParser(description="Run the bilingual intent chatbot.")
    commands = parser.add_subparsers(dest="command", required=True)
    cli = commands.add_parser("cli", help="Chat in your terminal")
    cli.add_argument("--message", help="Send one message and exit")
    web = commands.add_parser("web", help="Start the web demo on localhost")
    web.add_argument("--port", type=int, default=8000)
    args = parser.parse_args()
    bot = Chatbot()
    if args.command == "web":
        from .web import create_app

        create_app(bot).run(host="127.0.0.1", port=args.port)
        return 0
    if args.message is not None:
        try:
            print(bot.reply(args.message).text)
        except ValueError as exc:
            parser.error(str(exc))
        return 0
    print("Bilingual intent chatbot. Type /quit to exit.")
    while True:
        try:
            message = input("You: ")
        except (EOFError, KeyboardInterrupt):
            print()
            return 0
        if message.strip().casefold() == "/quit":
            return 0
        try:
            print(f"Chatbot: {bot.reply(message).text}")
        except ValueError as exc:
            print(exc)


if __name__ == "__main__":
    raise SystemExit(main())
