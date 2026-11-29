#!/usr/bin/env python3
"""Flag filler words and AI-tell phrases. File path or stdin.

Matching is stemmed: each banned entry and each candidate word are
reduced by the same suffix rules, so one entry catches its whole
family (delve catches delves, delved, delving).
"""
import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

SUFFIXES = [
    "ingly", "edly", "ing", "ed", "ies", "es", "s",
    "ly", "er", "est", "ness", "ment", "ity",
]


def stem(word):
    w = word.lower().strip("'")
    if w.endswith("'s"):
        w = w[:-2]
    for _ in range(2):
        changed = False
        for suf in SUFFIXES:
            if w.endswith(suf) and len(w) - len(suf) >= 3:
                if suf == "ies":
                    w = w[:-3] + "y"
                else:
                    w = w[: -len(suf)]
                changed = True
                break
        if not changed:
            break
    if len(w) > 3 and w.endswith("e"):
        w = w[:-1]
    return w


def load(path):
    if path:
        with open(path, encoding="utf-8") as f:
            return f.read()
    return sys.stdin.read()


def entries(path):
    out = []
    if not path.exists():
        return out
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            out.append(line.lower())
    return out


def allowed(text, names):
    cleaned = text
    for name in names:
        if name:
            cleaned = re.sub(re.escape(name), " ", cleaned, flags=re.I)
    return cleaned


def find_hits(text, names):
    body = allowed(text, names)
    words = re.findall(r"[A-Za-z][A-Za-z'-]*", body)
    word_stems = {}
    for w in words:
        word_stems.setdefault(stem(w), w)
    hits = []
    seen = set()
    hit_stems = set()
    for entry in entries(ROOT / "references" / "banned.txt"):
        key = f"word:{entry}"
        if key in seen:
            continue
        seen.add(key)
        parts = [p for p in re.split(r"[-\s]+", entry) if p]
        if len(parts) > 1:
            pattern = r"\b" + r"[-\s]".join(re.escape(p) for p in parts) + r"\b"
            if re.search(pattern, body, re.I):
                hits.append(key)
        elif stem(entry) in word_stems and stem(entry) not in hit_stems:
            hit_stems.add(stem(entry))
            hits.append(key)
    personal = ROOT / "references" / "personal-bans.txt"
    if personal.exists():
        for entry in entries(personal):
            entry = entry.split("#")[0].strip()
            if not entry:
                continue
            key = f"crossed:{entry}"
            if key in seen:
                continue
            seen.add(key)
            parts = [pt for pt in re.split(r"[-\s]+", entry) if pt]
            if len(parts) > 1:
                pattern = r"\b" + r"[-\s]".join(re.escape(pt) for pt in parts) + r"\b"
                if re.search(pattern, body, re.I):
                    hits.append(key)
            elif stem(entry) in word_stems and stem(entry) not in hit_stems:
                hit_stems.add(stem(entry))
                hits.append(key)
    lowered = body.lower()
    for phrase in entries(ROOT / "references" / "tells.txt"):
        key = f"tell:{phrase}"
        if key not in seen and phrase in lowered:
            seen.add(key)
            hits.append(key)
    return hits


def main():
    p = argparse.ArgumentParser()
    p.add_argument("file", nargs="?")
    p.add_argument("--allow", default="")
    args = p.parse_args()
    text = load(args.file)
    names = [n.strip() for n in args.allow.split(",") if n.strip()]
    hits = find_hits(text, names)
    if not hits:
        print("clean")
        return 0
    for hit in hits:
        print(hit)
    return 1


if __name__ == "__main__":
    sys.exit(main())
