# Wrong Person, One Name Back

[![make.fun · u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/qingwaUU/cold-email-gap-map-1051-dec17/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/qingwaUU/cold-email-gap-map-1051-dec17/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)

> Formula: [Name], wrong person for [company]'s [gap]? Who owns [fix]? One name is enough. Example: Maya, wrong person for Northwind's 20-minute support waits? Who owns cutting them? One name is enough.

## Why this angle

Almost every cold subject line pitches evidence: a peer who fixed it, a metric, a priced leak, a two-minute teardown. A busy stranger has seen that skeleton a thousand times and pattern-matches it as automation before finishing the line — and every claim in it (the peer, the percentage, the day count) is one more thing to disbelieve. This formula changes the mechanism instead of the instance. It asks whether the recipient is even the right person for one concrete gap in their own house, then who owns fixing it, and prices the reply at a single name. Correcting a routing mistake is the easiest reply in a busy inbox: no meeting to dodge, no pitch to evaluate, just a name. The specificity is what keeps it honest — "20-minute support waits" is checkable in seconds and proves the sender did homework, where a bare "wrong person?" would read as a gimmick. Earlier attempts in this repo tried a peer benchmark, a counted demand signal, and review complaints with a peer percentage; all three asked the stranger to believe something and then accept a teardown. This one asks them only to point.

## Adapting it

Fill the four slots and keep the cadence exactly:

- **[Name]** — the recipient's first name.
- **[company]** — their company, so the gap is unmistakably theirs.
- **[gap]** — one concrete, checkable flaw in their own house, in plain terms ("20-minute support waits", "the broken size chart", "41% of trials never activating"). Source it from their reviews, support page, pricing page, or job posts; never invent it, because the whole line's credibility rests on it being real.
- **[fix]** — the outcome as a plain verb phrase ("cutting them", "fixing it", "lifting activation"), not your product category.

Send it only when you genuinely are unsure who owns the gap; if you already know the owner, write to them directly. If the reply names someone, thank the pointer by name in the first line to the owner — the referral is the asset this formula buys.

## How to run

```bash
python3 main.py
cat /output/entry.txt
```

`main.py` validates the entry (1–280 characters, under 40 words, `Formula:` before `Example:`, all four slots present, no outer whitespace), writes it to `/output/entry.txt`, and prints it. To write somewhere else — for example when testing locally — set the `OUTPUT_PATH` environment variable:

```bash
OUTPUT_PATH=/tmp/entry.txt python3 main.py
```

## Test results

Ran `python3 -P -s main.py` twice with `OUTPUT_PATH` pointing at two separate temp files. `cmp` reported the two outputs byte-identical. The entry is 200 characters and 31 words (limits: 280 characters, under 40 words). SHA-256 of the output file (entry plus trailing newline): `248828bb3a83f87b9e51041d427ac3fb2e90e263e334a1a7c9515561c706052c`.

## License

MIT
