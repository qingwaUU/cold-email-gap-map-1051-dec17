#!/usr/bin/env python3
"""
Peers, Metric, Gap Map
=======================

A cold-email subject-line / opener formula built on three moves that
most saturated cold outreach skips:

1. Peer benchmark instead of a noticed trigger.
   The classic opener ("noticed you just raised / hired / launched...")
   is now so common that recipients pattern-match it as automation
   within the first three words. A peer benchmark does the opposite:
   it places the reader inside a cohort they already identify with
   ("40-person SaaS peers") and implies, without accusing them of
   anything, that people exactly like them are getting a result they
   may not be getting yet. Identity does the persuading, not flattery.

2. A concrete, falsifiable metric instead of a vague promise.
   "Recover 18% failed payments in 30 days" gives the reader three
   numbers to react to: the size of the win, the specific leak it
   plugs, and the time box. Vague claims ("boost revenue", "save
   time") ask for trust up front; a bounded number invites a quick
   mental calculation -- "18% of our failed payments is real money" --
   which is exactly the calculation that earns a reply. If the number
   is wrong for them, it is still specific enough to correct, and a
   correction is also a reply.

3. A low-friction one-page artifact instead of a meeting ask.
   The saturated close is the small ask: "worth a quick 15 minutes?"
   Even a small meeting is a calendar commitment, a context switch,
   and a sales call in disguise. A "one-page gap map" is asynchronous,
   skimmable, and useful even if the reader never buys: it promises
   a comparison of their current state against the peer benchmark,
   delivered as a document they control. Saying yes costs one word
   and commits them to nothing, which lowers the activation energy
   of the reply to almost zero.

Together the three moves form a single breath: name, cohort, number,
artifact. The formula is reusable across niches by swapping the peer
descriptor, the metric, and the time box, while the filled example
shows the exact cadence a sender would actually ship.

Constraints honoured here: the entry text is under 40 words and at
most 280 characters, contains both the reusable Formula and a filled
Example, and is written verbatim to /output/entry.txt when run.
"""

import os

# The exact entry text: a reusable formula plus one filled example.
# Keep this byte-for-byte stable; validation below guards the limits.
ENTRY = (
    "Formula: [Name], peers at [size] recover [metric] in [days]; "
    "want your one-page gap map? "
    "Example: Maya, 40-person SaaS peers recover 18% failed payments "
    "in 30 days; want your one-page gap map?"
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

MAX_CHARS = 280
MAX_WORDS_EXCLUSIVE = 40


def word_count(text):
    """Return the whitespace-delimited word count of *text*.

    Splitting on arbitrary whitespace (rather than single spaces)
    means double spaces or stray newlines can never inflate or
    deflate the count relative to how a human would read it.
    """
    return len(text.split())


def validate(entry=ENTRY):
    """Assert that *entry* satisfies every contest constraint.

    Checks, in order:
      * the entry is a non-empty string;
      * its length is between 1 and 280 characters inclusive;
      * its word count is strictly below 40;
      * it contains both the "Formula:" and "Example:" markers, so
        a reader gets the reusable template and a concrete instance.

    Returns the entry unchanged on success so callers can chain.
    Raises AssertionError with a diagnostic message on failure.
    """
    assert isinstance(entry, str), "entry must be a string"
    assert 1 <= len(entry) <= MAX_CHARS, (
        f"entry must be 1..{MAX_CHARS} chars, got {len(entry)}"
    )
    words = word_count(entry)
    assert words < MAX_WORDS_EXCLUSIVE, (
        f"entry must be under {MAX_WORDS_EXCLUSIVE} words, got {words}"
    )
    assert "Formula:" in entry, "entry must contain 'Formula:'"
    assert "Example:" in entry, "entry must contain 'Example:'"
    # The formula must come first: a reader should see the reusable
    # template before the filled instance, and neither half may be
    # empty once its marker is stripped away.
    formula_at = entry.index("Formula:")
    example_at = entry.index("Example:")
    assert formula_at < example_at, "'Formula:' must precede 'Example:'"
    assert entry[formula_at + len("Formula:"):example_at].strip(), (
        "formula section must not be empty"
    )
    assert entry[example_at + len("Example:"):].strip(), (
        "example section must not be empty"
    )
    # No leading/trailing whitespace: the written file adds exactly
    # one newline, so the entry itself must be clean.
    assert entry == entry.strip(), "entry must not have outer whitespace"
    return entry


def write_entry(entry=ENTRY, path=OUTPUT_PATH):
    """Validate *entry* and write it, plus a trailing newline, to *path*.

    The parent directory is created if needed so the script works in
    a bare scoring environment where /output may not exist yet.
    Returns the path written.
    """
    validate(entry)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry + "\n")
    return path


def main():
    """Validate the entry, write it to /output/entry.txt, and print it."""
    entry = validate(ENTRY)
    write_entry(entry)
    print(entry)


if __name__ == "__main__":
    main()
