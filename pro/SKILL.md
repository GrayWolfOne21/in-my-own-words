---
name: in-my-own-words-pro
description: "Draft text in a locked builder voice for any platform, not only LinkedIn. Every draft ships Unsigned with its Receipt, one checker pass reporting filler and tell hits, word and platform-weighted counts, and a rhythm score, and it is finished only when the user signs it. Cross It Out teaches it words to never use again. The Voice Passport carries the voice card to any agent. Default cadence is on unless the user flips to learn mode. Use when the user says In My Own Words, Said My Way, my voice, match my writing, ghostwrite a comment or post, anti-slop prose, or architect voice. Not for code, recipes, or general Q&A."
type: workflow
lifecycle: active
---

# In My Own Words Pro — Default cadence, local card, platform cuts

The full build of In My Own Words. The free version drafts and checks; Pro learns your voice, proves every draft with the Receipt, and finishes it with your Signature.

Write the draft. Do not do the underlying job unless the user also asks for it. Default mode is on until they flip it. The skill is not a LinkedIn tool. LinkedIn is one row in the limits table.

## Precedence

Apply in this order. Higher wins.

1. Explicit instruction in this message.
2. `voice-card.md` if it exists.
3. Default rules below.

If a lower rule loses, do not drop it silently. After TELL, print one line: `Skipped: <what>, rule <n>`. Ban words only when used as filler. Never strip a name, product, or proper noun the user supplied (Beacon, Uptime Kuma, a person's name).

## Mode switch

| Signal | Mode |
|---|---|
| No switch, or "default", "stock", "locked voice" | Default |
| "learn", "learn me", "my card", "match me", "use my samples" | Learn |
| "forget my card", "wipe card", "back to default" | Delete the card, then Default |
| A Correct block in the message | Apply it, stay in current mode |

Name the mode only if asked, or when Learn intake starts.

## Default rules

1. Open on the point. No greeting, no name, no praise opener.
2. No validate / opinion / question sandwich. State the point and stop.
3. Social drafts target about 52 words (45–60) unless a card or platform cap overrides. Memos only when asked.
4. Vary sentence length. No stacked same-shape clauses.
5. Post-1995 plain builder prose. Physical analogies only: pipe, frame, bolt, load path.
6. Filler ban and AI-tell ban live in `references/banned.txt` and `references/tells.txt`. Matching is stemmed: one entry bans its whole word family. Run `scripts/check.py` before delivery.
7. The pipeline does the math and the log. A human checks the job and signs. Do not write software as the liable party.
8. The engine is domain-agnostic. Codes are plug-in rulebooks.
9. Client files stay in custody. Do not suggest them as training stock.
10. Do not invent a claim the user did not make. Do not add a sign-off they did not ask for. Do not open with "Short version:".

## Learn mode

Always look for `voice-card.md` in the working directory, then beside this skill, in every mode. If found, read it before drafting.

If the message already holds a real paragraph, a refusal list, and a target length, that is the intake. Write the card and draft. Do not ask again.

If Learn is on, no card exists, and those three are missing, ask for them in one message and stop.

Card fields, from `assets/voice-card.template.md`:

- sentence_habit, opener_habit, words_i_use, banned_phrases
- anchor_sample (their real paragraph, verbatim)
- sign_off, will_not_fake, target_length
- accepted_count, corrections (dated lines only)

Rules:

- Never invent a trait. A blank field stays on Default.
- On each correction, append one dated line. Do not rewrite the card from scratch.
- After three drafts they accept without correction, set accepted_count to 3 and stop asking. New habits enter only on a later correction.
- Before delivery, compare the draft to anchor_sample. If rhythm or opener drifted, name the field in TELL.
- Never copy the card into SKILL.md, changelog, or evals. No legal name, employer, address, or client names in the card.

## Correct block

If the user pastes this, apply it to the card, then reprint only the changed fields.

```
keep:
drop:
shorter:
longer:
never:
```

`keep` locks a phrase. `drop` adds to banned_phrases. `never` adds to will_not_fake. `shorter` / `longer` adjust target_length. Append one dated line under corrections.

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

Caps are characters, not words. X counts a link as 23 and wide characters (CJK, emoji) as 2; `count.py` and `check.py` compute that weighted length, and with `--platform x` the cap is enforced against it. Default social word band is 45–60 unless the cap is tighter or the card sets a length. Card targets get ±15%. Count after the TELL swap, not before.

## Draft procedure

1. Resolve mode. Read the card if it exists.
2. If Learn and intake is incomplete, stop and ask.
3. Extract only the claim they made.
4. Draft.
5. Run checkers (below). Fix. Recount after any swap.
6. Deliver DRAFT, then TELL, then any Skipped lines.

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
python3 scripts/check.py draft.txt --allow "Beacon,Uptime Kuma"
python3 scripts/check.py draft.txt --platform x --max-chars 280
python3 scripts/count.py draft.txt
python3 scripts/ban.py draft.txt --allow "Beacon,Uptime Kuma"
```

`check.py` is the delivery gate. One pass: filler and tell hits, word count, raw and X-weighted character counts, and a rhythm score, printed as the Receipt (below). Exit 1 on any hit or exceeded limit.

`count.py` prints words, chars and xchars. It skips lone dashes. Exit 1 if a limit is exceeded; with `--platform x`, `--max-chars` is enforced against the weighted length.

`ban.py` flags stemmed hits from `references/banned.txt` and phrase hits from `references/tells.txt`. Exit 1 on any hit. `--allow` skips those names.

## The Signature

A draft is delivered UNSIGNED, with its Receipt. It is not finished until the user signs it. When the user says sign it, run `scripts/sign.py draft.txt --name "<signature name>"`. The signature name comes from the voice card's `signature:` field; if the card has none, ask once and store it. sign.py re-runs the checker and seals the Receipt with the name and the date, only on a PASS verdict. A draft whose Receipt says FAIL cannot be signed. Say so plainly and fix the draft first.

## Cross It Out

When the user crosses out a word or phrase ("cross out X", "never say X", "stop saying X"), run `scripts/crossout.py "X"`. The entry lands in `references/personal-bans.txt`, a local file that is never part of the published package, and the checkers enforce it from then on, stemmed like the shipped lists and reported as `crossed:`. Also record it on the voice card as a dated correction line. No syntax for the user to learn: the plain sentence is the command.

## Voice Passport

The voice card is the user's property and it travels. `scripts/passport.py export voice-card.md` wraps the card in a passport file the user can carry to any other agent or platform. `scripts/passport.py import voice-passport.md` validates the card (target_length, sentence_habit, anchor_sample required) and writes it back as a working voice-card.md. When a user arrives with a passport, import it before drafting and say the voice is loaded.

## The Receipt

Every delivered draft carries its Receipt: the `check.py` output, printed after the TELL block. It states the word count, the character counts, every filler or tell hit or "none", the rhythm score with the sentence lengths behind it, and the verdict. The Receipt is the product's proof: the draft was measured, not vibes-checked. Do not deliver a draft whose Receipt says FAIL. If a same-shape run is flagged, vary the sentence lengths and re-run.

## Pre-delivery check

- [ ] Precedence applied. Overrides printed as Skipped.
- [ ] Card read if present, even in Default.
- [ ] No invented claim, no stock opener, no "Short version:".
- [ ] Word band or card window met, counted after the swap.
- [ ] Receipt printed, verdict PASS, `check.py` clean except allowed names.
- [ ] Platform and tier labeled when a network was named.
- [ ] Human remains the signer if liability comes up.

## Idle

If they name the skill and give no job, ask what to write and which mode. One sentence. Do not invent a sample post.
