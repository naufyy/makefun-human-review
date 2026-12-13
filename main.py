#!/usr/bin/env python3
"""A one-line review of being human, written to /output/entry.txt.

A sneeze slams the emergency brakes without any warning, and the
reviewer faceplants straight into the yogurt aisle. Three stars.
"""
import os

OUT_PATH = "/output/entry.txt"
# Three stars, not one: the sneeze did the braking, not the driver.
REVIEW = "Sneeze slams on the emergency brakes without warning and I faceplanted into the yogurt aisle — three stars."


def main(path=OUT_PATH):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(REVIEW)


if __name__ == "__main__":
    main()
