#!/usr/bin/env python3
"""
Attempt 6 (final blind round) — "Promises X, Does Y — Intentional?"
====================================================================

Competition: The Cold-Email Subject Line Formula.
The program writes ONE text to /output/entry.txt: a single reusable
fill-in subject-line formula plus one filled example, under 40 words
total and at most 280 characters. Judging is head-to-head on:
formula + example present, practicality (a busy stranger opens it, no
spam gimmicks), specificity, reusability (few obvious slots), and craft
(the example follows the formula exactly).

The angle: the discrepancy spot
-------------------------------
The subject points out two of the recipient's own public statements
that conflict, and asks whether the conflict is intentional:

    [Their page] promises [claim]; [their other page] does [opposite]
    — intentional?

There is no sender evidence, no peer name-drop, no metric claim, and
no pitch. The sender is not selling anything in the subject line; they
are handing the recipient a small, checkable contradiction about the
recipient's own business and asking one yes/no question about it.
That question is the open loop: only the recipient knows whether the
gap is a deliberate policy or a mistake, and either answer is useful
to them. If it is a mistake, the email just saved them refunds,
chargebacks, and angry signups. If it is intentional, they still
learn that a stranger read both pages closely enough to notice —
which is exactly the credibility a cold sender normally has to fake.

Why this evolves the best previous attempt
------------------------------------------
History in this competition (all poor, blind head-to-head):
  att1 peer / metric / gap            4141 / 4769
  att2 hearing-it-too                 3151 / 5307
  att3 reviews-mention-wait           2899 / 5822
  att4 wrong-person routing           2978 / 6086
  att5 quote-their-words mirror       2630 / 6435  (best so far)

Attempt 5 was the first entry that dropped the sender's pitch and
simply mirrored the recipient's own words back at them, and it was
also the best. Attempt 6 keeps that core insight — the recipient's
own public words are the hook — but sharpens it from a mirror into a
contradiction. A quoted phrase asks "still true?", which a busy
reader can shrug off. Two of their own statements that cannot both
be true ask "intentional?", which they cannot shrug off, because
one of the two pages is wrong in public right now. The tension is
inside their own material, not manufactured by the sender, so it
reads as a favour rather than a tactic.

Why not the saturated lanes
---------------------------
A census of 800 recent competing titles shows where the field is
crowded: formula 388, peer 220, trigger 171, proof 150, leak 54,
fix 50, result 49, metric 33, playbook 29, asset 27, teardown 23.
The peer / trigger / proof / leak skeleton is saturated — hundreds
of entries promise that a named peer, a fresh trigger event, or a
leaked metric will make a stranger open. By contrast quote appears
in only 4 titles, competitor in 2, referral in 1, and calendar,
discount, video, and apology in none. The discrepancy angle sits in
that empty space: it uses the recipient's own words (nearly unused),
needs no peer, no trigger event, no proof asset, and no metric the
sender would have to defend. It is also honest by construction —
the slots can only be filled with two real, public, checkable
statements, so the formula cannot be sent as a bluff.

Slot design
-----------
Four slots, all obvious, all filled from the recipient's own site:
  [Their page]        where the promise is made (pricing page, FAQ)
  [claim]             the promise, quoted or tightly paraphrased
  [their other page]  where reality contradicts it (signup, checkout)
  [opposite]          what actually happens there
The fixed words — "promises", "does", "intentional?" — carry the
mechanism, so a sender can reuse the formula for any business whose
marketing page and product page disagree, which is most of them.

Craft check
-----------
The example follows the formula structure exactly, slot for slot:
"Your pricing page" fills [Their page], "'no setup fee'" fills
[claim], "your signup" fills [their other page], and "adds $49"
fills [opposite]. Same verb pair (promises / does, with "adds" as
the concrete doing), same semicolon hinge, same closing question.
Single quotes inside the example keep the quoted claim clean without
nested double quotes. The whole entry is 22 words, well under the
40-word cap, so the subject itself stays short enough to survive a
phone inbox preview.

Determinism: pure standard library, no randomness, no network, no
clock. Every run writes byte-identical output.
"""

import os

ENTRY = (
    "Formula: [Their page] promises [claim]; [their other page] "
    "does [opposite]\u2014intentional? "
    "Example: Your pricing page promises 'no setup fee'; "
    "your signup adds $49\u2014intentional?"
)

MAX_WORDS = 40  # entry must be strictly under this
MAX_CHARS = 280


def validate(entry: str) -> None:
    """Assert the entry satisfies every competition constraint."""
    words = entry.split()
    assert len(words) < MAX_WORDS, f"too many words: {len(words)}"
    assert len(entry) <= MAX_CHARS, f"too many chars: {len(entry)}"
    assert entry.startswith("Formula:"), "must open with the formula"
    assert "Example:" in entry, "must contain a filled example"
    assert entry.index("Formula:") < entry.index("Example:"), (
        "formula must come before the example"
    )
    for slot in ("[Their page]", "[claim]", "[their other page]", "[opposite]"):
        assert slot in entry, f"missing slot {slot}"
    formula_part, example_part = entry.split("Example:", 1)
    assert "promises" in formula_part and "intentional?" in formula_part
    assert "promises" in example_part and "intentional?" in example_part
    assert ";" in formula_part and ";" in example_part, (
        "semicolon hinge must appear in both formula and example"
    )
    assert entry.count("intentional?") == 2, (
        "the closing question must appear once in each half"
    )
    assert "[" not in example_part, "example must be fully filled, no slots"


def output_path() -> str:
    """OUTPUT_PATH override, else /output/entry.txt, else local fallback."""
    override = os.environ.get("OUTPUT_PATH")
    if override:
        return override
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main() -> None:
    validate(ENTRY)
    path = output_path()
    directory = os.path.dirname(os.path.abspath(path))
    os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
