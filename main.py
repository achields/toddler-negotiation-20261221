#!/usr/bin/env python3
"""Toddler negotiation entry: one bedtime line, written and verified."""

import os
from pathlib import Path

OFFER = (
    "One more story, then I sleep — that's my final offer, "
    "and I brought my own blanket as collateral."
)
CHAR_CAP = 120


def check_offer(text):
    """A toddler gets one line, inside the cap, with the joke intact."""
    assert text and "\n" not in text, "exactly one line, please"
    assert len(text) <= CHAR_CAP, "the negotiator is over the cap"
    assert "story" in text and "sleep" in text, "bedtime stakes missing"


def destination():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "output"
    return Path(folder) / "entry.txt"


def emit():
    check_offer(OFFER)
    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(OFFER, encoding="utf-8")
    landed = target.read_text(encoding="utf-8")
    assert landed == OFFER, "the written offer changed in transit"
    check_offer(landed)
    print(f"{len(OFFER)}/{CHAR_CAP} chars -> {target}")
    print(OFFER)


if __name__ == "__main__":
    emit()
