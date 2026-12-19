"""Their Words, Still True? — a cold email subject-line formula.

Four earlier mechanisms in this repo — a peer benchmark, a counted demand
signal, review complaints, and identity routing — all stuck at the field
median. Looking at why: each one pitches the sender's evidence. A peer
name, a counted signal, a teardown, a proof point: that is the skeleton
that fills this field, and recipients pattern-match it as bulk before they
read a word. The alternatives ask a vague or clever question, which costs
nothing to ignore because it is about nobody in particular.

This formula runs a different mechanism: the mirror. It quotes the
recipient's own public words back at them, verbatim, and asks whether that
claim still holds after one concrete change. There is no sender evidence
to skim past and no claim to disbelieve — the hook is their own sentence,
and the tension is whether it survived the change. Specificity here is not
a filled-in company name; it is a real quote that only this recipient
could have written. Two slots keep it short, and the example mirrors the
formula exactly so the pattern is obvious at a glance. Pure standard
library, deterministic: same entry bytes on every run.
"""

import os

ENTRY = (
    'Formula: "[their exact words]" — still true after [change]? '
    'Example: "Support answers in minutes" — still true after '
    "Northwind doubled its signups?"
)

SLOTS = ("[their exact words]", "[change]")


def validate(entry: str = ENTRY) -> str:
    """Check the entry against the field limits and return it unchanged."""
    assert isinstance(entry, str) and entry, "entry must be a non-empty string"
    assert entry == entry.strip(), "entry must have no outer whitespace"
    assert 1 <= len(entry) <= 280, f"entry length {len(entry)} outside 1-280"
    assert len(entry.split()) < 40, "entry must stay under 40 words"

    formula_at = entry.find("Formula:")
    example_at = entry.find("Example:")
    assert formula_at != -1, "entry must contain 'Formula:'"
    assert example_at != -1, "entry must contain 'Example:'"
    assert formula_at < example_at, "'Formula:' must come before 'Example:'"

    formula_part = entry[formula_at:example_at]
    example_part = entry[example_at + len("Example:"):].strip()
    for slot in SLOTS:
        assert slot in formula_part, f"slot {slot!r} missing from formula part"
    assert example_part, "example must be non-empty"
    return entry


def output_path() -> str:
    """Return the output path, honouring the OUTPUT_PATH override."""
    return os.environ.get("OUTPUT_PATH") or "/output/entry.txt"


def write_entry(entry: str = ENTRY) -> str:
    """Validate the entry, write it plus a trailing newline, return path."""
    validate(entry)
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry + "\n")
    return path


def main() -> None:
    entry = validate()
    write_entry(entry)
    print(entry)


if __name__ == "__main__":
    main()
