#!/usr/bin/env python3
"""
Hearing It Too? — counted demand, not peer proof.

Most cold subject lines lean on saturated shapes: a peer benchmark
("teams like yours..."), a noticed trigger ("saw you just hired..."),
or a proof claim ("we helped X cut Y"). A busy stranger pattern-
matches those as automation at a glance. This formula instead reports
a counted inbound signal: a real number of people in the recipient's
role recently asked for one specific capability. The count is
checkable, the period makes it current, and nothing is claimed about
the recipient's own stack. It closes with a hearing check, not a
meeting ask or an invented artifact: "hearing it too?" invites a
one-word reply and stays honest if they say no. Five obvious slots
keep it reusable; the example mirrors the formula exactly.
"""

import os

ENTRY = (
    "Formula: [Name], [number] [audience] asked us for "
    "[capability] this [period] — hearing it too? "
    "Example: Maya, 31 ops leads asked us for audit logs "
    "this quarter — hearing it too?"
)

SLOTS = ("[Name]", "[number]", "[audience]", "[capability]", "[period]")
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
