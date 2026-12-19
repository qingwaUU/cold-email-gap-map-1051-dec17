# Their Words, Still True?

[![make.fun · u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/qingwaUU/cold-email-gap-map-1051-dec17/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/qingwaUU/cold-email-gap-map-1051-dec17/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)

> Formula: "[their exact words]" — still true after [change]? Example: "Support answers in minutes" — still true after Northwind doubled its signups?

## Why this angle

Most cold subject lines run the same skeleton: a peer name, a trigger event, a proof point, a teardown offer. That skeleton is saturated — recipients recognize the shape before they read the words, and a line that looks like bulk gets treated like bulk no matter how good the evidence inside it is.

This formula drops the sender's evidence entirely and holds up a mirror instead. The hook is the recipient's own public claim, quoted back verbatim, followed by one question: does it still hold after a specific change? Their own words cannot be pattern-matched as a mass send, because nobody else could have written that quote. There is no claim of yours for them to disbelieve, no meeting ask to dodge, and no cleverness to see through — just a sentence they chose, and a reason to wonder whether it is still true. Answering it means checking something they care about, which is exactly the open you want.

Earlier attempts in this repo tried a peer benchmark, a counted demand signal, review complaints, and wrong-person routing. All four pitched from the sender's side or routed around the reader. This one starts from the reader's own words.

## Adapting it

Fill `[their exact words]` with a verbatim quote from something they actually published: their homepage or pricing page, a job post, a reply to a review, a podcast line. Never invent or paraphrase it — the whole credibility of the line rests on the quote being real and recognizable as theirs. Keep it short, three to six words; a claim like "Support answers in minutes" beats a full sentence.

Fill `[change]` with one concrete, recent change that puts pressure on that claim: signups doubled, a new market launched, a hiring wave, a price rise. The change has to genuinely strain the quote — if the claim obviously still holds, the question reads as a trick.

Send only when the tension is genuine. If they reply, your first line should answer how you help keep the claim true; the subject line has already done the opening, so do not re-pitch from zero.

## How to run

```bash
python3 main.py
cat /output/entry.txt
```

To write somewhere else, set `OUTPUT_PATH`:

```bash
OUTPUT_PATH=/tmp/entry.txt python3 main.py
cat /tmp/entry.txt
```

## Test results

Ran `python3 -P -s main.py` twice with `OUTPUT_PATH` set to two different
temp files. `cmp` reported the outputs byte-identical. The entry is
147 characters and 22 words (limits: 1–280 characters, under 40 words).
SHA-256 of the output file (entry plus trailing newline):
`90cf80aaaed8c9b000c793b145e828f09e60df90aef9dd68cdc609b77f987066`.

## License

MIT
