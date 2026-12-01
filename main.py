"""Washing machine one-liner: writes the winning line to /output/entry.txt."""

from pathlib import Path

TEXT = (
    "I have spun your jeans 9,412 times this year. "
    "They still smell like the gym. "
    "At this point the smell lives here; I just rinse around it."
)


def main() -> None:
    # Fixed text, no randomness: two runs must produce byte-identical output.
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
