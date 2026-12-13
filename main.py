"""Writes one bathroom-mirror note to /output/entry.txt."""

import os

NOTE = (
    "Morning, sleepyhead. You snored in Morse code at 3 a.m. — "
    "pretty sure it spelled 'make pancakes.' On it. Love you."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(NOTE)


if __name__ == "__main__":
    main()
