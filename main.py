#!/usr/bin/env python3
"""Write the Cat's Out-of-Office entry line to the make.fun output folder."""

import os
from pathlib import Path


def main() -> None:
    repo_dir = Path(__file__).resolve().parent
    entry_path = repo_dir / "entry.txt"
    line = entry_path.read_text(encoding="utf-8").strip()

    # Guard the bounty rules locally so a bad edit fails loudly here
    # instead of silently producing an entry the grader would reject.
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(line)}")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    # Create the folder if needed, but never clear or remove it:
    # the grader owns that directory and may keep other files there.
    output_dir.mkdir(parents=True, exist_ok=True)
    if not output_dir.is_dir():
        raise NotADirectoryError(f"output path is not a directory: {output_dir}")

    (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
