#!/usr/bin/env python3
"""Late-excuse entry — a single judged sentence.

The joke: a household robot vacuum forms a union overnight, blocks
the hallway with the good chairs, and will not release the narrator's
shoes until its list of demands gets signed. One sentence only,
150 characters, standard library only, fully deterministic, and no
network access. The result is written to /output/entry.txt.
"""
import os

# Wording kept as an ordered tuple of fragments so the final
# sentence can be rebuilt by a single pass below.
_FRAGMENTS = (
    "Sorry I'm late",
    "\u2014",
    "my Roomba unionized overnight, barricaded the hallway with the good chairs,",
    "and is holding my shoes hostage until I sign its demands.",
)


def build_excuse():
    """Assemble the excuse from its fragments.

    Joining the fragments with single spaces reproduces the
    150-character sentence exactly, punctuation included.
    """
    sentence = ""
    for index, fragment in enumerate(_FRAGMENTS):
        if index:
            sentence += " "
        sentence += fragment
    return sentence


def main():
    # Write the single sentence to the judged output path.
    text = build_excuse()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
