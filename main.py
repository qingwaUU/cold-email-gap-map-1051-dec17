#!/usr/bin/env python3
"""
23 Reviews Mention the Wait — their own reviews name the flaw.

Two earlier shapes failed in this field. A peer benchmark with an
invented artifact read as automation, and a counted demand signal
("31 ops leads asked us for audit logs — hearing it too?") was novel
but abstract: nothing about the recipient, no loss named, no concrete
next step. The entries that survive pairwise judging share a skeleton:
a flaw in the recipient's own house, counted evidence, a named peer
who fixed it, and a tiny timed ask. Almost everyone instances that
skeleton as a checkout leak or a hiring trigger, so a busy stranger
pattern-matches it as wallpaper.

This formula keeps the skeleton and moves the flaw to the recipient's
own public reviews. A repeated complaint in their reviews is theirs,
verifiable in seconds, and impossible to dismiss as a generic claim:
23 strangers already wrote the subject line for you. The peer clause
proves the complaint is fixable, with a percentage and a day count,
and the close offers a two-minute teardown instead of a meeting.
Seven obvious slots keep it reusable for any business with reviews;
the example mirrors the formula exactly.
"""

import os

ENTRY = (
    "Formula: [Name], [count] [company] reviews mention "
    "[complaint] — [peer] cut theirs [x%] in [days] days; "
    "want a 2-min teardown? "
    "Example: Maya, 23 Northwind reviews mention 20-minute "
    "waits — Fern cut theirs 31% in 14 days; want a "
    "2-min teardown?"
)

SLOTS = ("[Name]", "[count]", "[company]", "[complaint]",
         "[peer]", "[x%]", "[days]")
MAX_CHARS, MAX_WORDS_EXCLUSIVE = 280, 40


def validate(entry=ENTRY):
    """Assert contest limits, marker order, slots, and clean edges."""
    assert isinstance(entry, str) and entry, "entry must be non-empty text"
    assert 1 <= len(entry) <= MAX_CHARS, f"entry is {len(entry)} chars"
    words = len(entry.split())
    assert words < MAX_WORDS_EXCLUSIVE, f"entry is {words} words"
    assert entry == entry.strip(), "entry has outer whitespace"
    assert "Formula:" in entry, "missing Formula: marker"
    assert "Example:" in entry, "missing Example: marker"
    formula_at = entry.index("Formula:")
    example_at = entry.index("Example:")
    assert formula_at < example_at, "Formula: must precede Example:"
    formula = entry[formula_at:example_at]
    for slot in SLOTS:
        assert slot in formula, f"formula missing slot {slot}"
    assert entry[example_at + len("Example:"):].strip(), "empty example"
    return entry


def output_path():
    """Return the OUTPUT_PATH override, else the contest default."""
    return os.environ.get("OUTPUT_PATH") or "/output/entry.txt"


def write_entry(entry=ENTRY, path=None):
    """Validate and write the entry plus one newline; return path."""
    validate(entry)
    path = path or output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry + "\n")
    return path


def main():
    """Validate, write, and print the entry."""
    entry = validate(ENTRY)
    write_entry(entry)
    print(entry)


if __name__ == "__main__":
    main()
