# In My Own Words Lite

Draft text in one locked, plain builder voice, on any platform, and check the words before they ship. Free.

This is the free version. It drafts in the Default cadence and runs the word checks. The full build, [In My Own Words Pro](#in-my-own-words-pro), learns your own voice, proves every draft with the Receipt, and finishes it with your Signature.

## What is in it

- `SKILL.md` — the cadence rules, precedence with `Skipped:` lines, the platform pack (nine networks, free and paid caps), and the TELL diff format.
- `scripts/ban.py` — flags filler stems and AI-tell phrases. Matching is stemmed: one entry bans its whole word family (delve catches delves, delved, delving). Names you supply are never stripped.
- `scripts/count.py` — word count plus raw and X-weighted character counts (a link counts 23 on X, wide characters count 2), with cap enforcement.
- `references/banned.txt` (77 stems), `references/tells.txt` (229 phrases) — the lists the checker enforces.
- `examples/sample-draft.md` — a 52-word sample that passes both checkers.
- `evals/` — trigger and behavior test cases.

No invented claims, no stock openers, no filler. The human signs; the software never carries the liability.

## In My Own Words Pro

Pro is a separate skill by the same creator, $6.99 one time. It adds what a word checker cannot carry:

- **Learn mode and the voice card.** It learns your voice from your samples and drafts in it. The card lives in your workspace and is never uploaded.
- **The Receipt.** One checker pass reporting hits, counts, and a rhythm score, printed with every draft.
- **The Signature.** Drafts ship Unsigned. They are finished when you sign them, and the Receipt seals with your name and the date.
- **Cross It Out.** Cross out any word or phrase in plain words and it is never used again.
- **Voice Passport.** Export your voice card to one portable file and import it into any agent.

## License

MIT. See `LICENSE` in the source repository.
