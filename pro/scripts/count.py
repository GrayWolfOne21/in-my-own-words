#!/usr/bin/env python3
"""Word and character count. File path or stdin. Skips lone dashes.

Also reports the X-weighted length: a URL counts as 23, and wide
characters (CJK, emoji) count as 2, matching how X counts a post.
With --platform x, --max-chars is enforced against the weighted
length instead of the raw length.
"""
import argparse
import re
import sys

URL_RE = re.compile(r"(https?://|www\.)\S+", re.I)

WIDE_RANGES = [
    (0x1100, 0x11FF), (0x2E80, 0x9FFF), (0xA000, 0xA4CF),
    (0xAC00, 0xD7A3), (0xF900, 0xFAFF), (0xFE30, 0xFE4F),
    (0xFF00, 0xFF60), (0xFFE0, 0xFFE6), (0x1F000, 0x1FAFF),
    (0x2600, 0x27BF), (0x20000, 0x2FFFD), (0x30000, 0x3FFFD),
]


def char_weight(ch):
    cp = ord(ch)
    if cp == 0xFE0F:
        return 0
    for lo, hi in WIDE_RANGES:
        if lo <= cp <= hi:
            return 2
    return 1


def x_weighted(text):
    total = 0

    def take_url(m):
        nonlocal total
        total += 23
        return " "

    rest = URL_RE.sub(take_url, text)
    for ch in rest:
        total += char_weight(ch)
    return total


def load(path):
    if path:
        with open(path, encoding="utf-8") as f:
            return f.read()
    return sys.stdin.read()


def words(text):
    count = 0
    for raw in text.split():
        token = raw.strip(".,;:!?()[]{}\"'")
        if token in {"-", "--", "—"}:
            continue
        if token:
            count += 1
    return count


def main():
    p = argparse.ArgumentParser()
    p.add_argument("file", nargs="?")
    p.add_argument("--max-chars", type=int, default=0)
    p.add_argument("--min-words", type=int, default=0)
    p.add_argument("--max-words", type=int, default=0)
    p.add_argument("--platform", default="")
    args = p.parse_args()
    text = load(args.file)
    w = words(text)
    c = len(text.strip())
    x = x_weighted(text.strip())
    print(f"words={w} chars={c} xchars={x}")
    measured = x if args.platform.lower() == "x" else c
    failed = False
    if args.max_chars and measured > args.max_chars:
        label = "xchars" if args.platform.lower() == "x" else "chars"
        print(f"over {label}: {measured} > {args.max_chars}", file=sys.stderr)
        failed = True
    if args.min_words and w < args.min_words:
        print(f"under words: {w} < {args.min_words}", file=sys.stderr)
        failed = True
    if args.max_words and w > args.max_words:
        print(f"over words: {w} > {args.max_words}", file=sys.stderr)
        failed = True
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
