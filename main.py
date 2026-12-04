"""A tiny script that saves a one-line excuse for arriving late to work.

The excuse blames a secret emergency meeting between the alarm clock,
the car, and the traffic lights, who all agreed to put the boss's
patience to the test. The program writes that sentence to a text file
so it can be submitted as the entry. The meeting minutes, sadly, were
also late.
"""

import os

LINE = "I wasn't late — my alarm clock, my car, and the traffic lights held an emergency meeting about my punctuality and voted unanimously to test my boss's patience instead."

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    """Write the late-to-work excuse to the output file."""
    if not 1 <= len(LINE) <= 280:
        raise ValueError("LINE must be between 1 and 280 characters long")

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(OUTPUT_FILE, 0o644)


if __name__ == "__main__":
    main()
