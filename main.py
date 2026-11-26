"""Produce the fixed bounty entry as exact, newline-free UTF-8 bytes."""

from pathlib import Path
import os


WORD = "Tweaktator"


def entry_bytes(word: str) -> bytes:
    """Validate a single word before encoding any output."""
    if not 1 <= len(word) <= 30:
        raise ValueError("Entry must be between 1 and 30 characters long.")
    if any(letter.isspace() for letter in word):
        raise ValueError("Entry cannot contain whitespace.")
    if not word.isalpha():
        raise ValueError("Entry must contain letters only.")
    return word.encode("utf-8")


def main() -> None:
    payload = entry_bytes(WORD)
    destination = Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(payload)


if __name__ == "__main__":
    main()
