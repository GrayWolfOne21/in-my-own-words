#!/usr/bin/env python3
"""One-pass checker: filler and tell hits, word and character counts
(raw and X-weighted), and a rhythm score. Prints the Receipt.

The rhythm score measures sentence-length spread. A draft of
same-length sentences reads flat no matter what words it uses, so the
score rises with spread and falls when three or more sentences in a
row land within two words of each other (a same-shape run).
"""
import argparse
import re
import statistics
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ban import find_hits  # noqa: E402
from count import words, x_weighted  # noqa: E402


def load(path):
    if path:
        with open(path, encoding="utf-8") as f:
            return f.read()
    return sys.stdin.read()


def sentence_lengths(text):
    parts = re.split(r"[.!?]+", text)
    out = []
    for part in parts:
        n = words(part)
        if n:
            out.append(n)
    return out


def rhythm(text):
    lens = sentence_lengths(text)
    if len(lens) < 3:
        return None, lens, False
    mean = statistics.mean(lens)
    spread = statistics.pstdev(lens)
    cv = spread / mean if mean else 0.0
    score = round(100 * min(cv / 0.55, 1.0))
    run = False
    for i in range(len(lens) - 2):
        trio = lens[i : i + 3]
        # Short punches are a style, not flatness. A run only counts
        # when all three sentences are medium or long and near-equal.
        if min(trio) >= 7 and max(trio) - min(trio) <= 2:
            run = True
            score = min(score, 40)
            break
    return score, lens, run


def main():
    p = argparse.ArgumentParser()
    p.add_argument("file", nargs="?")
    p.add_argument("--allow", default="")
    p.add_argument("--platform", default="")
    p.add_argument("--max-chars", type=int, default=0)
    p.add_argument("--min-words", type=int, default=0)
    p.add_argument("--max-words", type=int, default=0)
    args = p.parse_args()
    text = load(args.file)
    names = [n.strip() for n in args.allow.split(",") if n.strip()]

    hits = find_hits(text, names)
    w = words(text)
    c = len(text.strip())
    x = x_weighted(text.strip())
    measured = x if args.platform.lower() == "x" else c
    score, lens, run = rhythm(text)

    fails = []
    if hits:
        fails.append("hits")
    if args.max_chars and measured > args.max_chars:
        fails.append("chars")
    if args.min_words and w < args.min_words:
        fails.append("words")
    if args.max_words and w > args.max_words:
        fails.append("words")

    print("RECEIPT")
    print(f"words: {w}")
    if args.platform:
        print(f"chars: {c} | x-weighted: {x} | platform: {args.platform}")
    else:
        print(f"chars: {c} | x-weighted: {x}")
    if hits:
        print("filler and tells: " + ", ".join(hits))
    else:
        print("filler and tells: none")
    if score is None:
        print(f"rhythm: not scored ({len(lens)} sentence(s))")
    else:
        line = f"rhythm: {score}/100 | sentences: {len(lens)} | lengths: {','.join(str(n) for n in lens)}"
        if run:
            line += " | same-shape run flagged"
        print(line)
    print("verdict: " + ("PASS" if not fails else "FAIL"))
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
