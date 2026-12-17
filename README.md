# Hearing It Too?

[![make.fun · u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/qingwaUU/cold-email-gap-map-1051-dec17/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/qingwaUU/cold-email-gap-map-1051-dec17/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)

> Formula: [Name], [number] [audience] asked us for [capability] this [period] — hearing it too? Example: Maya, 31 ops leads asked us for audit logs this quarter — hearing it too?

## Why this angle

Most cold subject lines assert something: peers like you are winning, we noticed your trigger, we helped someone cut a metric. Those shapes are saturated, so a busy stranger pattern-matches them as automation before finishing the line. This formula reports instead of asserting. A counted number of people in the recipient's own role recently asked for one specific capability — that is a demand signal, not a pitch claim. The count makes it concrete and checkable, the period ("this quarter") makes it current rather than evergreen filler, and the capability names a plausible gap without claiming anything about the recipient's own stack, results, or shortcomings. There is no invented artifact to deliver and no meeting being smuggled in. The close is a hearing check — "hearing it too?" — which flatters the recipient's ear for their market and can be answered in one word, yes or no. Either answer starts a real conversation; a "no" is still honest information, which is why the line does not feel like a trap.

## Adapting it

Fill the five slots and keep the cadence exactly:

- **[Name]** — the recipient's first name.
- **[number]** — a real count only. Use actual inbound requests you can stand behind if asked; never round up into fiction, because the credibility of the whole line rests on this number.
- **[audience]** — the recipient's peers by role (e.g. "ops leads"), so they instantly see people like them in the signal.
- **[capability]** — one specific thing they could plausibly lack today (e.g. "audit logs"), not a vague outcome like "efficiency".
- **[period]** — a recent window ("this quarter", "this month") so the demand reads as current.

If the count is small, say so plainly — "7 ops leads asked us…" is more believable than a suspiciously round 50. If nobody has actually asked, do not send this line; pick a different formula rather than inventing demand.

## How to run

```bash
python3 main.py
cat /output/entry.txt
```

`main.py` validates the entry (1–280 characters, under 40 words, `Formula:` before `Example:`, all five slots present, no outer whitespace), writes it to `/output/entry.txt`, and prints it. To write somewhere else — for example when testing locally — set the `OUTPUT_PATH` environment variable:

```bash
OUTPUT_PATH=/tmp/entry.txt python3 main.py
```

## Test results

Ran `main.py` twice with `OUTPUT_PATH` pointing at two separate temp files. `cmp` reported the two outputs byte-identical. The entry is 177 characters and 30 words (limits: 280 characters, under 40 words). SHA-256 of the output file (entry plus trailing newline): `4daec4edafd6f8aaead6f9f857dd51a8872a64371a3877a28550b6ba560e73d6`.

## License

MIT
