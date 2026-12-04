"""Funniest Late Excuse: One Sentence, Judged.

A deterministic, standard-library-only program that writes a single
original one-sentence excuse for arriving late to a meeting to
/output/entry.txt.

The excuse is fixed text: no input, no network, no randomness, so the
same bytes are produced on every run. Its joke escalates the lateness
through three increasingly absurd obstacles -- a parade, a wedding,
then one very committed goose -- and pays off on the goose, which
refuses to negotiate: a concrete detail that makes the excuse sound
like a real person blurting it out.
"""

import os

# The excuse: spoken apology, then escalation (parade, wedding,
# goose), then the twist (the goose refused to negotiate). Invented
# here; 1-199 characters per the gate.
EXCUSE = (
    "Sorry I'm late \u2014 my GPS rerouted me through a parade, a "
    "wedding, and one very committed goose who refused to negotiate."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    text = EXCUSE
    assert 1 <= len(text) <= 199, f"excuse is {len(text)} chars"
    assert text.strip(), "excuse must not be only whitespace"
    # One sentence: a single period at the end, so the whole joke lands
    # in one breath with no second sentence to lean on.
    assert text.count(".") == 1 and text.endswith("."), "excuse must be one sentence"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
