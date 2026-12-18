#!/usr/bin/env python3
"""
Wrong Person, One Name Back — identity routing instead of proof.

Three earlier shapes crawled to the median of this field: a peer
benchmark with an invented artifact, a counted demand signal, and
the recipient's own review complaints paired with a peer's cut
percentage and a two-minute teardown. All three pitched evidence:
a metric to believe, a peer to trust, a meeting in disguise to
accept. The whole field titles that same skeleton — peer, trigger,
proof, leak, teardown — so a busy stranger pattern-matches it as
automation before finishing the line.

This formula changes mechanism, not instance. It asks whether the
recipient is even the right person for one concrete, checkable gap
in their own house, then who owns fixing it, and prices the reply
at a single name. There is no claim to disbelieve and no meeting
to dodge; correcting a routing mistake is the easiest reply in a
busy inbox, and the specific gap proves the sender did homework.
Four obvious slots keep it reusable for any sender and any offer;
the example mirrors the formula exactly.
"""

import os

ENTRY = (
    "Formula: [Name], wrong person for [company]'s [gap]? "
    "Who owns [fix]? One name is enough. "
    "Example: Maya, wrong person for Northwind's 20-minute "
    "support waits? Who owns cutting them? One name is enough."
)

SLOTS = ("[Name]", "[company]", "[gap]", "[fix]")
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
