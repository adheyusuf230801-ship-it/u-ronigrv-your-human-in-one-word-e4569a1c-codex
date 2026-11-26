"""Independently verify two fresh runs without third-party dependencies."""

import hashlib
import os
from pathlib import Path
import subprocess
import sys
import tempfile


ROOT = Path(__file__).resolve().parent


def check_output(data: bytes) -> str:
    word = data.decode("utf-8", errors="strict")
    if not 1 <= len(word) <= 30:
        raise ValueError("Output must contain 1 to 30 characters.")
    if data.endswith((b"\n", b"\r")):
        raise ValueError("Output must not have a trailing newline.")
    if any(character.isspace() for character in word):
        raise ValueError("Output must not contain whitespace or line separators.")
    if not word.isalpha():
        raise ValueError("Output must be one alphabetic word.")
    return word


def verify() -> None:
    scratch = ROOT / ".verify"
    scratch.mkdir(exist_ok=True)
    outputs = []
    words = []
    with tempfile.TemporaryDirectory(prefix="check-", dir=scratch) as temporary:
        for run in (1, 2):
            output_dir = Path(temporary) / f"run-{run}"
            output_dir.mkdir()
            environment = os.environ.copy()
            environment["OUTPUT_DIR"] = str(output_dir)
            environment["PYTHONDONTWRITEBYTECODE"] = "1"
            subprocess.run(
                [sys.executable, str(ROOT / "main.py")],
                cwd=ROOT,
                env=environment,
                check=True,
                capture_output=True,
                timeout=10,
            )
            data = (output_dir / "entry.txt").read_bytes()
            words.append(check_output(data))
            outputs.append(data)
    if outputs[0] != outputs[1]:
        raise ValueError("The two runs produced different bytes.")
    print(f"PASS: {words[0]} ({len(words[0])} characters)")
    print("Valid UTF-8; one word; no whitespace or trailing newline; identical runs.")
    for run, data in enumerate(outputs, start=1):
        print(f"Run {run} SHA-256: {hashlib.sha256(data).hexdigest()}")


def main() -> int:
    try:
        verify()
    except (OSError, subprocess.SubprocessError, UnicodeError, ValueError) as error:
        print(f"FAIL: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
