# In My Own Words Pro

An agent skill that drafts text in one locked, plain builder voice, on any platform, and proves it with scripts instead of promises.

The full build. The free version continues as In My Own Words; Pro is a separate Agensi listing at $6.99 one time. The line began as Said My Way: https://agensi.io/skills/said-my-way

## The features with names

- **The Receipt.** Every draft ships with its measurements: counts, hits, a rhythm score, and a PASS or FAIL verdict.
- **The Signature.** Drafts arrive Unsigned. The draft is finished when you sign it, and the Receipt seals with your name and the date. A failing draft cannot be signed.
- **Cross It Out.** Say "never use that word" and it is never used again. Your crossed-out list is enforced by the same checker, and it stays on your machine.
- **Voice Passport.** Your voice card exports to one portable file. Carry it to any agent, import it, and your voice is there. It never leaves your hands.

## What it does

- **Default cadence, on unless flipped.** Open on the point. No greeting, no praise opener, no validate/opinion/question sandwich. Varied sentence length, post-1995 plain builder prose.
- **Learn mode.** Builds a local `voice-card.md` from your real writing: sentence habit, opener habit, words you use, phrases you refuse, an anchor sample, and dated corrections. The card stays local and is never copied into the skill.
- **Precedence with receipts.** Your instruction beats the card, the card beats the defaults. When a rule overrides you, the skill prints a `Skipped:` line naming what was dropped and which rule dropped it.
- **Script checks before delivery.** `scripts/ban.py` flags filler words (`references/banned.txt`) and AI-tell phrases (`references/tells.txt`), with an allowlist so names you supplied are never stripped. `scripts/count.py` holds social drafts to a 45 to 60 word band and enforces per-platform character caps, free and paid tiers.
- **Correct block.** Paste `keep / drop / shorter / longer / never` and the skill updates the card with one dated line and reprints only the changed fields.

Hard lines: never invent a claim the user did not make, never strip a supplied name or product, and a human signs. The software never presents itself as the liable party.

## Layout

- `SKILL.md` — the skill itself: modes, precedence, platform caps, draft procedure, output shape
- `scripts/check.py` — the delivery gate: one pass, prints the Receipt. `scripts/ban.py`, `scripts/count.py` — the individual checkers (Python 3, no dependencies)
- `references/banned.txt`, `references/tells.txt` — the filler and tell lists
- `assets/voice-card.template.md` — the Learn mode card template
- `examples/sample-draft.md` — a sample that lands inside the word band
- `evals/` — trigger tests and behavior evals

## Quick check

```bash
python3 scripts/ban.py your-draft.txt --allow "Beacon,Uptime Kuma"
python3 scripts/count.py your-draft.txt --max-chars 280
```

`ban.py` exits 1 and prints each hit (`word:` or `tell:`) when a draft is dirty, and prints `clean` when it passes. Matching is stemmed, so one entry bans its whole word family. `count.py` prints words, chars and the X-weighted length (link = 23, wide characters = 2) and exits 1 when a limit is exceeded. `check.py` runs everything in one pass and prints the Receipt: counts, hits, a rhythm score built from sentence-length spread, and a PASS or FAIL verdict.
