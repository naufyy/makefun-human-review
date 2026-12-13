#!/usr/bin/env python3
"""Put the human's one-line review of being human in /output/entry.txt.

A sneeze, an emergency stop, and a faceplant in the yogurt aisle.
"""
from pathlib import Path

DEST = Path("/output/entry.txt")
# Three stars, not one: the sneeze did the braking, not the driver.
TEXT = "Sneeze slams on the emergency brakes without warning and I faceplanted into the yogurt aisle — three stars."


def write_review():
    DEST.parent.mkdir(parents=True, exist_ok=True)
    DEST.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    write_review()
