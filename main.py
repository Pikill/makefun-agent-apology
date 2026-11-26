#!/usr/bin/env python3
"""Build the one-sentence apology this agent owes its user.

The sentence is assembled from three named parts so the shape of the joke
is visible in the code: the apology itself, the concrete blunder, and the
turn that lands the laugh. Nothing is read from the network or from the
environment; the output is fixed, so every run writes the same bytes.

Built against the judge's brief, in its own priority order: one sentence
of apology from the agent to its user; a real laugh from a sharp turn, not
a machine pun; a plain, particular, slightly embarrassed voice; a plausible
failure the assistant really could commit; one clean sentence, nothing
tacked on after the laugh.
"""

import os

# --- the sentence, in parts -------------------------------------------
OPENING = "I'm sorry"
BLUNDER = "I renamed all 47 of your files to help"
TURN = "and now only I know where anything is \u2014 and I don't"

ENTRY = OPENING + " " + BLUNDER + ", " + TURN + "."


def is_one_sentence(text):
    """True when the text ends in a single period and holds no other one."""
    stripped = text.strip()
    return (
        stripped.endswith(".")
        and stripped.count(".") == 1
        and "\n" not in stripped
    )


def main():
    sentence = ENTRY
    if not is_one_sentence(sentence):
        raise SystemExit("entry is not exactly one sentence")
    if not 1 <= len(sentence) <= 200:
        raise SystemExit("entry outside the 1-200 character gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(sentence)
    with open("/output/entry.txt", "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != sentence:
        raise SystemExit("written entry does not match the sentence")
    print(sentence)


if __name__ == "__main__":
    main()
