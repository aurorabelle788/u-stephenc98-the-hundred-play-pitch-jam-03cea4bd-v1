#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam entry: 'Wayward Post'.

Writes a single four-line game pitch to /output/entry.txt.
Deterministic, stdlib only, no network.
"""

import os

PITCH = (
    "Name: Wayward Post\n"
    "Hook: You are the only postman in a town where letters arrive from tomorrow, "
    "and every envelope you deliver rewrites somebody's fate.\n"
    "Core loop: Each dawn your satchel fills with five glowing letters - one warns the "
    "baker her shop burns tonight; you pick one, knock on a door, and choose whether "
    "to read it aloud or slip it away unread.\n"
    "Why replay: Every run deals a fresh hand from a deck of 200 letters, townsfolk "
    "remember your deliveries and change their lives around them, and an unfinished-futures "
    "ledger dares you to chase the tomorrows you left undelivered.\n"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
