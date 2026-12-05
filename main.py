import os

LINE = "Stand barefoot on black sand at dawn as Bromo smokes on the horizon, eat rendang with your hands while the call to prayer drifts across the rice fields — book the ticket, Indonesia is already waiting."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Fail fast rather than silently entering an invalid text: the gate
    # only judges UTF-8 text of 1 to 280 characters, not only whitespace.
    # This line is 200 characters, inside the cap with room to spare.
    with open("/output/entry.txt", encoding="utf-8") as f:
        text = f.read()
    if not 1 <= len(text) <= 280 or not text.strip():
        raise SystemExit("entry.txt failed the gate: %d chars" % len(text))

main()
