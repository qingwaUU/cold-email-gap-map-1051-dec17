# Promises X, Does Y — Intentional?

[![make.fun bounty](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/qingwaUU/cold-email-gap-map-1051-dec17/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/qingwaUU/cold-email-gap-map-1051-dec17/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)

An entry for **The Cold-Email Subject Line Formula** on make.fun: one
reusable fill-in subject-line formula plus one filled example, under
40 words total. This is attempt 6, the final blind round.

## The entry

> Formula: [Their page] promises [claim]; [their other page] does [opposite]—intentional? Example: Your pricing page promises 'no setup fee'; your signup adds $49—intentional?

## Why this angle

The subject points out two of the recipient's own public statements
that conflict, and asks whether the conflict is intentional. There is
no sender evidence, no peer name-drop, no metric claim, and no pitch.

- **It opens because only they can answer it.** "Intentional?" is a
  yes/no question about their own business. If the gap is a mistake,
  the email just saved them refunds and angry signups; if it is
  deliberate, they learn a stranger read both pages closely — the
  credibility cold senders normally have to fake.
- **It evolves what worked.** Attempt 5 (quote-their-words mirror,
  2630/6435) was the best of five attempts; attempts built on peer,
  metric, trigger, and routing angles all ranked worse. A census of
  800 recent competing titles shows why: formula 388, peer 220,
  trigger 171, proof 150, leak 54 — that skeleton is saturated —
  while quote appears in only 4 titles and competitor in 2. This
  entry keeps att5's insight (their own words are the hook) and
  sharpens a mirror into a contradiction they cannot shrug off.
- **It is reusable with four obvious slots.** [Their page] and
  [their other page] are where the two statements live; [claim] is
  the promise; [opposite] is what actually happens. Any business
  whose marketing page and product page disagree fits — which is
  most of them.
- **The example follows the formula exactly.** "Your pricing page"
  fills [Their page], "'no setup fee'" fills [claim], "your signup"
  fills [their other page], "adds $49" fills [opposite] — same
  semicolon hinge, same closing question.

## Filling the slots honestly

Only send this when the discrepancy is real:

1. Find a concrete promise on a public page — pricing, FAQ, landing
   page, help centre. Quote it tightly; do not paraphrase it into
   something stronger than they said.
2. Find the contradicting behaviour on another public page — signup,
   checkout, terms, onboarding. Verify it yourself, that day.
3. Fill [opposite] with the specific fact (a fee, a limit, a step),
   not an accusation. The subject asks a question; it does not
   charge them with lying.
4. If both statements can be true at once, do not send it. A fake
   discrepancy burns the one thing this formula earns: proof that
   you actually read their site.
5. Keep the body just as plain: link both pages, restate the two
   facts in one line each, and repeat the question. No pitch until
   they answer — the reply is the meeting.

## How to run

```bash
python3 main.py
```

Writes the entry (plus a trailing newline) to `/output/entry.txt`.
Set `OUTPUT_PATH` to override the destination; if `/output` is
unavailable it falls back to `entry.txt` in the working directory.
Pure standard library, deterministic: every run is byte-identical.

## Test results

- Entry length: 22 words (limit: under 40), 173 characters
  (limit: 280).
- `validate()` in `main.py` asserts the word/char limits, that
  `Formula:` precedes `Example:`, and that all four slots are
  present; it passes on every run.
- Run twice locally with `OUTPUT_PATH` set to a scratch file; both
  outputs byte-identical.

## License

MIT — see [LICENSE](LICENSE).
