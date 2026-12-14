"""Write the one-line oversleeping excuse to /output/entry.txt."""

import os

SETUP = "My alarm rang, I negotiated a five-minute extension,"
TWIST = "and my subconscious signed a two-hour treaty."
MAX_CHARS = 120


def build_line() -> str:
    line = f"{SETUP} {TWIST}"
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    return line


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(build_line())


if __name__ == "__main__":
    main()
