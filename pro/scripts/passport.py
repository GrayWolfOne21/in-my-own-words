#!/usr/bin/env python3
"""Voice Passport. Carry a voice card between agents and platforms.

export: wrap a voice-card.md in a passport file with a header.
import: validate a passport (or a plain card) and write it back out
as voice-card.md at the target path. The card never leaves the
user's own files; this script only copies and checks it.
"""
import argparse
import sys
from datetime import date
from pathlib import Path

REQUIRED = ["target_length", "sentence_habit", "anchor_sample"]


def validate(text):
    missing = [f for f in REQUIRED if f"{f}:" not in text]
    return missing


def main():
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="cmd", required=True)
    e = sub.add_parser("export")
    e.add_argument("card")
    e.add_argument("--out", default="voice-passport.md")
    i = sub.add_parser("import")
    i.add_argument("passport")
    i.add_argument("--out", default="voice-card.md")
    args = p.parse_args()

    src = Path(args.card if args.cmd == "export" else args.passport)
    if not src.exists():
        print(f"not found: {src}")
        return 1
    text = src.read_text(encoding="utf-8")
    if args.cmd == "import" and "IN MY OWN WORDS" in text and "---" in text:
        text = text.split("---", 1)[1].lstrip("\n")
    missing = validate(text)
    if missing:
        print("invalid card, missing fields: " + ", ".join(missing))
        return 1
    out = Path(args.out)
    if args.cmd == "export":
        header = (
            "IN MY OWN WORDS — VOICE PASSPORT\n"
            f"exported: {date.today().isoformat()}\n"
            "Carry this file to any agent. Import it and the voice travels with you.\n"
            "---\n"
        )
        out.write_text(header + text, encoding="utf-8")
        print(f"passport written: {out}")
    else:
        out.write_text(text, encoding="utf-8")
        print(f"voice card imported: {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
