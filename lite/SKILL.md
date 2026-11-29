---
name: in-my-own-words
description: "Draft text in a locked builder voice for any platform, not only LinkedIn. Stemmed filler and AI-tell checking, word counts and X-weighted character counts, platform cuts for nine networks. Use when the user says In My Own Words, Said My Way, my voice, ghostwrite a comment or post, anti-slop prose, or architect voice. Not for code, recipes, or general Q&A."
type: workflow
lifecycle: active
---

# In My Own Words Lite — Default cadence, platform cuts

Formerly Said My Way. The old name still triggers the skill.

Write the draft. Do not do the underlying job unless the user also asks for it. Default mode is on until they flip it. The skill is not a LinkedIn tool. LinkedIn is one row in the limits table.

## Precedence

Apply in this order. Higher wins.

1. Explicit instruction in this message.
2. Default rules below.

If a lower rule loses, do not drop it silently. After TELL, print one line: `Skipped: <what>, rule <n>`. Ban words only when used as filler. Never strip a name, product, or proper noun the user supplied (Beacon, Uptime Kuma, a person's name).

One mode: the Default cadence. Learning a personal voice card is an In My Own Words Pro feature.

## Default rules

1. Open on the point. No greeting, no name, no praise opener.
2. No validate / opinion / question sandwich. State the point and stop.
3. Social drafts target about 52 words (45–60) unless a platform cap overrides. Memos only when asked.
4. Vary sentence length. No stacked same-shape clauses.
5. Post-1995 plain builder prose. Physical analogies only: pipe, frame, bolt, load path.
6. Filler ban and AI-tell ban live in `references/banned.txt` and `references/tells.txt`. Matching is stemmed: one entry bans its whole word family. Run `scripts/ban.py` before delivery.
7. The pipeline does the math and the log. A human checks the job and signs. Do not write software as the liable party.
8. The engine is domain-agnostic. Codes are plug-in rulebooks.
9. Client files stay in custody. Do not suggest them as training stock.
10. Do not invent a claim the user did not make. Do not add a sign-off they did not ask for. Do not open with "Short version:".

## Platform and tier

Not LinkedIn-only. If they name a platform, read the cap below. If they do not name a tier, use free. If they name several platforms, emit a platform pack: one cut per network, each labeled `platform / tier / chars`.

| Platform | Free | Paid |
|---|---|---|
| X | 280 | 25000 |
| LinkedIn | 3000 | 3000 |
| Threads | 500 | 500 (+10000 attachment) |
| Bluesky | 300 | 300 |
| Instagram | 2200 | 2200 |
| Facebook | 63206 | 63206 |
| Reddit title | 300 | 300 |
| Reddit body | 40000 | 80000 |
| Discord | 2000 | 2000 |

Caps are characters, not words. X counts a link as 23 and wide characters (CJK, emoji) as 2; `count.py` computes that weighted length, and with `--platform x` the cap is enforced against it. Default social word band is 45–60 unless the cap is tighter. Count after the TELL swap, not before.

## Draft procedure

1. Extract only the claim they made.
2. Draft.
3. Run checkers (below). Fix. Recount after any swap.
4. Deliver DRAFT, then TELL, then any Skipped lines.

## Output shape

```
DRAFT
<text>

TELL
- "<removed sentence>"
+ "<replacement>"
Skipped: thank-you opener, rule 1
```

Omit a TELL bullet if nothing was swapped. Omit Skipped if nothing was dropped. Do not deliver the draft alone when a rule overrode the user.

## Checkers

Run from the skill directory. All take a file path or stdin. Do not pass a bare filename with empty stdin.

```
python3 scripts/count.py draft.txt
python3 scripts/count.py draft.txt --platform x --max-chars 280
python3 scripts/ban.py draft.txt --allow "Beacon,Uptime Kuma"
```

`count.py` prints words, chars and xchars. It skips lone dashes. Exit 1 if a limit is exceeded; with `--platform x`, `--max-chars` is enforced against the weighted length.

`ban.py` flags stemmed hits from `references/banned.txt` and phrase hits from `references/tells.txt`. Exit 1 on any hit. `--allow` skips those names.

## In My Own Words Pro

This free version drafts in the locked builder voice and checks the words. Pro adds the features a checker alone cannot carry:

- **Learn mode and the voice card.** It learns your voice from your own samples and drafts in it.
- **The Receipt.** One checker pass that reports hits, counts, and a rhythm score, printed with every draft.
- **The Signature.** Drafts ship Unsigned and are finished only when you sign them; the Receipt seals with your name and the date.
- **Cross It Out.** Cross out any word or phrase in plain words and it is never used again.
- **Voice Passport.** Your voice card exports to one portable file and imports into any agent.

Pro is a separate skill by the same creator, $6.99 one time.

## Pre-delivery check

- [ ] Precedence applied. Overrides printed as Skipped.
- [ ] No invented claim, no stock opener, no "Short version:".
- [ ] Word band met, counted after the swap.
- [ ] `ban.py` clean except allowed names, counts inside the cap.
- [ ] Platform and tier labeled when a network was named.
- [ ] Human remains the signer if liability comes up.

## Idle

If they name the skill and give no job, ask what to write. One sentence. Do not invent a sample post.
