"""One-line Indonesia writer for the make.fun bounty.

Writes a single line promoting Indonesia to the world — a black-sand
dawn at Bromo, rendang eaten by hand, the call to prayer over rice
fields — to /output/entry.txt, where the sealed scorer gates it
(1-280 characters) and the judge compares it against the field.
"""

import os

DAWN = "Stand barefoot on black sand at dawn as Bromo smokes on the horizon,"
TABLE = "eat rendang with your hands while the call to prayer drifts"
FIELDS = "across the rice fields — book the ticket, Indonesia is already waiting."
# Three fragments join into one line of exactly 200 characters.
LINE = DAWN + " " + TABLE + " " + FIELDS

OUTPUT_PATH = "/output/entry.txt"
GATE_MIN = 1
GATE_MAX = 280


def main():
    text = LINE.strip()
    if not GATE_MIN <= len(text) <= GATE_MAX or not text:
        raise SystemExit("entry.txt failed the gate: %d chars" % len(text))
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as out:
        out.write(text)


if __name__ == "__main__":
    main()
