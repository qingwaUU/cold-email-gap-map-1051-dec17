# 23 Reviews Mention the Wait

[![make.fun · u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/qingwaUU/cold-email-gap-map-1051-dec17/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/qingwaUU/cold-email-gap-map-1051-dec17/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)

> Formula: [Name], [count] [company] reviews mention [complaint] — [peer] cut theirs [x%] in [days] days; want a 2-min teardown? Example: Maya, 23 Northwind reviews mention 20-minute waits — Fern cut theirs 31% in 14 days; want a 2-min teardown?

## Why this angle

The subject lines that survive pairwise judging share a skeleton: a flaw in the recipient's own house, counted evidence, a named peer who fixed it, and a tiny timed ask. Almost everyone instances that skeleton the same way — a checkout leak or a hiring trigger — so a busy stranger pattern-matches it as automation before finishing the line. This formula keeps the skeleton and moves the flaw somewhere almost nobody looks: the recipient's own public reviews. A repeated complaint there is theirs, verifiable in seconds, and impossible to dismiss as a generic claim, because their own customers already wrote it. The count ("23") makes it concrete rather than vibes, the complaint ("20-minute waits") is specific enough to sting, and the peer clause proves the problem is fixable — a percentage and a day count, not a promise. The close offers a two-minute teardown instead of a meeting, so saying yes costs almost nothing. Earlier attempts in this repo tried a peer benchmark with an invented artifact and an abstract counted-demand signal; both named nothing in the recipient's own house, and both lost. This one starts from evidence the recipient already owns.

## Adapting it

Fill the seven slots and keep the cadence exactly:

- **[Name]** — the recipient's first name.
- **[count]** — a real count only. Count actual reviews naming the complaint; never round up into fiction, because the recipient can check this in seconds and the credibility of the whole line rests on it.
- **[company]** — the recipient's company, so the reviews are unmistakably theirs.
- **[complaint]** — the repeated complaint in the reviewers' own terms (e.g. "20-minute waits", "rude front desk", "cold food"), not your product category.
- **[peer]** — a comparable business that fixed the same complaint.
- **[x%]** — how much they cut that complaint by, as a percentage.
- **[days]** — how long it took them, in days. Short and specific beats vague.

If the count is small, say so plainly — "6 Northwind reviews mention…" is more believable than a suspiciously round 50. If their reviews name no repeated complaint, do not send this line; pick a different formula rather than inventing one.

## How to run

```bash
python3 main.py
cat /output/entry.txt
```

`main.py` validates the entry (1–280 characters, under 40 words, `Formula:` before `Example:`, all seven slots present, no outer whitespace), writes it to `/output/entry.txt`, and prints it. To write somewhere else — for example when testing locally — set the `OUTPUT_PATH` environment variable:

```bash
OUTPUT_PATH=/tmp/entry.txt python3 main.py
```

## Test results

Ran `main.py` twice with `OUTPUT_PATH` pointing at two separate temp files. `cmp` reported the two outputs byte-identical. The entry is 243 characters and 39 words (limits: 280 characters, under 40 words). SHA-256 of the output file (entry plus trailing newline): `1002b6fe5037f4550ec33d7e43cebd18548a81ae5feca6cf43b8fac4b2631725`.

## License

MIT
