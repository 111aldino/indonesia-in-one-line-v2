#!/usr/bin/env python3
"""Indonesia in One Line (v2) — entry writer.

Writes a single 219-character line to /output/entry.txt.
One concrete moment (a Komodo dragon crossing the beach, claws audible
on the sand), one twist (the visitor is the guest, not the other way
round), and a direct call to book the flight.
Standard library only; no network, no input files.
"""

import os

ENTRY = (
    "A three-metre dragon crosses the beach in front of you on Komodo, "
    "close enough to hear its claws on the sand \u2014 and your guide just "
    "shrugs: 'He lives here. You are the guest.' Book the flight; the "
    "dragons aren't waiting."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # The grader reads outputs as another user: leave the file world-readable.
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
