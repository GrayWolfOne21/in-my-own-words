# Changelog
## 2026-11-28 (upcoming update, in preparation, not yet published)
- Renamed: Said My Way becomes In My Own Words. The old name still triggers the skill.
- ban.py matching is stemmed. One entry now bans its whole word family (delve catches delves, delved, delving), and hits report once per family.
- count.py reports the X-weighted length (a link counts 23, wide characters count 2) and enforces caps against it with --platform x.
- New merged checker, scripts/check.py: one pass for hits, counts, and a rhythm score, printed as the Receipt. The Receipt ships with every draft as the named proof feature.
- The Signature: drafts ship Unsigned with their Receipt and are finished only when the user signs. scripts/sign.py seals a passing Receipt with the user's name and the date; a failing draft cannot be signed.
- Cross It Out: the user crosses out any word or phrase in plain words and it is never used again. scripts/crossout.py writes it to a local personal ban list the checkers enforce.
- Voice Passport: the voice card exports to a portable passport file and imports into any other agent, validated on the way in. scripts/passport.py.
- Released as two versions. The free skill continues as In My Own Words with the Lite feature set: the locked builder voice, stemmed filler and tell checking, word and X-weighted counting, platform cuts. This full build ships separately as In My Own Words Pro at $6.99 one time, carrying Learn mode and the voice card, the Receipt with rhythm score, the Signature, Cross It Out, and the Voice Passport.
- banned.txt deduplicated (myriad, innovative, seamless, empower each appeared twice).
- Listing description corrected to match the shipped skill: the full filler and tell lists (77 stems, 200+ phrases) and all platforms, replacing the old copy that described 20+ words and a LinkedIn focus.
- Version moves to 1.2 when this update publishes. Public source repository prepared alongside. Nothing is posted until the update itself ships.

## 2026-10-11
- Remake from agency test. Precedence with Skipped lines. Card read in every mode. Intake accepted in-message.
- count.py takes a file or stdin, skips lone dashes, counts after the tell swap. Card targets use ±15%.
- ban.py plus banned.txt and tells.txt. Names the user supplies are allowlisted, not stripped.
- Platform pack with free and paid caps. Not LinkedIn-only.
- Learn card stores rhythm, opener, anchor sample, accepted_count, dated corrections.
- Correct block (keep/drop/shorter/longer/never). Diff TELL. No invented claims.

## 2026-10-04
- Initial skill. Default builder cadence plus local voice-card learn mode. No author identity in the package.
