#!/usr/bin/env python3
"""Write a one-line Monday-morning excuse to a text file."""

import argparse
from pathlib import Path

EXCUSE = (
    "My alarm snoozed itself, my keys hid in the fridge, "
    "and Monday arrived before my patience had even woken up."
)


def validate(text: str) -> None:
    # Contest constraints: exactly one ASCII line, at most 160 characters.
    if "\n" in text or "\r" in text:
        raise ValueError(
            "Excuse must be a single line (remove any line breaks)."
        )
    if len(text) > 160:
        raise ValueError(f"Excuse must be at most 160 characters (got {len(text)}).")
    if not text.isascii():
        raise ValueError("Excuse must contain only ASCII characters.")


def main() -> None:
    parser = argparse.ArgumentParser(description="Write a one-line Monday excuse.")
    parser.add_argument(
        "--output",
        default="/output/entry.txt",
        help="Path to write the excuse to (default: /output/entry.txt).",
    )
    args = parser.parse_args()

    validate(EXCUSE)

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(EXCUSE + "\n", encoding="ascii")
    print(EXCUSE)


if __name__ == "__main__":
    main()
