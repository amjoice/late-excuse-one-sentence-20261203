#!/usr/bin/env python3
"""Funniest Late Excuse - one sentence, judged.

A single sentence: the funniest excuse for walking into a meeting late.
A robot vacuum unionizes overnight, barricades the hallway with the good
chairs, and holds the narrator's shoes hostage until its demands are
signed. Pure stdlib, deterministic, no network, no secrets; writes one
sentence of 150 characters to /output/entry.txt.
"""
import os

# The excuse, assembled from its halves so the wording stays in one place.
_OPENING = "Sorry I'm late"
_DASH = "\u2014"
_CAUSE = "my Roomba unionized overnight, barricaded the hallway with the good chairs,"
_PAYOFF = "and is holding my shoes hostage until I sign its demands."


def build_excuse():
    """Return the full one-sentence excuse, exactly 150 characters."""
    return " ".join((_OPENING, _DASH, _CAUSE, _PAYOFF))


def main():
    excuse = build_excuse()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(excuse)


if __name__ == "__main__":
    main()
