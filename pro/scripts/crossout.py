#!/usr/bin/env python3
"""Cross It Out. Add a word or phrase to the personal ban list.

Usage: python3 scripts/crossout.py "circle back"
The entry lands in references/personal-bans.txt with today's date.
ban.py and check.py enforce it from then on, stemmed like the
shipped lists. The file is local to the user's install; it is never
part of the published package.
"""
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TARGET = ROOT / "references" / "personal-bans.txt"


def main():
    if len(sys.argv) < 2 or not sys.argv[1].strip():
        print("usage: crossout.py \"word or phrase\"")
        return 1
    phrase = " ".join(sys.argv[1:]).strip().lower()
    existing = []
    if TARGET.exists():
        existing = [ln.split("#")[0].strip().lower() for ln in TARGET.read_text(encoding="utf-8").splitlines()]
    if phrase in existing:
        print(f"already crossed out: {phrase}")
        return 0
    with open(TARGET, "a", encoding="utf-8") as f:
        f.write(f"{phrase}  # crossed out {date.today().isoformat()}\n")
    print(f"crossed out: {phrase}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
