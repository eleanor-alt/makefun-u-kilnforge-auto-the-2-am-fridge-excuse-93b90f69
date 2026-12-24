#!/usr/bin/env python3
"""Write one fridge excuse to /output/entry.txt (fallback: ./out/entry.txt).

Deterministic and standard-library only.
"""

import os

LINE = (
    "Sorry, I blinked during my 2 AM defrost; "
    "the snacks unionized and staged a walkout."
)


def validate(line: str) -> None:
    """Enforce the gate: 1-100 UTF-8 chars, one line, at most 15 words."""
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 100:
        raise ValueError(f"entry must be 1-100 characters, got {len(line)}")
    if len(line.split()) > 15:
        raise ValueError(f"entry must be at most 15 words, got {len(line.split())}")
    if line != line.strip():
        raise ValueError("entry must not have surrounding white space")
    if len(line) >= 2 and line[0] == line[-1] and line[0] in "\"'":
        raise ValueError("entry must not be wrapped in quotation marks")
    line.encode("utf-8")  # must be encodable as UTF-8


def write_entry(directory: str, data: bytes) -> None:
    """Write entry.txt into directory and verify it reads back byte-identical."""
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(data)
    with open(path, "rb") as fh:
        if fh.read() != data:
            raise OSError(f"read-back mismatch for {path}")


def main() -> None:
    validate(LINE)
    data = (LINE + "\n").encode("utf-8")
    try:
        write_entry("/output", data)
    except OSError:
        write_entry("./out", data)


if __name__ == "__main__":
    main()
