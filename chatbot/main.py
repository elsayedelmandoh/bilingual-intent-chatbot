"""Compatibility launcher for the interactive CLI."""

import sys
from pathlib import Path

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from src.bilingual_chatbot.__main__ import main

    sys.argv.insert(1, "cli")
    raise SystemExit(main())
