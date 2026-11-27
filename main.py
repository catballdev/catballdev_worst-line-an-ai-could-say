#!/usr/bin/env python3
"""Entry script for the make.fun 'Worst Line an AI Could Say' competition.

This module reads the entry text from line.txt and writes it to entry.txt
in the output directory specified by the MAKEFUN_OUTPUT_DIR environment
variable (or /output if not set). The output file is created with 0644
permissions to ensure it is readable by everyone.

The script is deterministic: running it multiple times with the same input
produces identical output bytes.
"""
import os

from pathlib import Path


def main() -> None:
    """Read line.txt and write its contents to entry.txt in the output directory."""
    # Resolve the path to line.txt relative to this script's location.
    # Using Path(__file__).resolve().parent ensures we find line.txt
    # even when the script is run from a different working directory.
    script_dir = Path(__file__).resolve().parent
    line_path = script_dir / "line.txt"

    # Read the entry text as UTF-8 text.
    with open(line_path, "r", encoding="utf-8") as f:
        content = f.read()

    # Determine the output directory: use MAKEFUN_OUTPUT_DIR env var if set,
    # otherwise default to /output.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    # Create the output directory if it doesn't exist.
    Path(output_dir).mkdir(parents=True, exist_ok=True)

    # Write the content to entry.txt in the output directory.
    output_path = Path(output_dir) / "entry.txt"
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(content)

    # Set file permissions to 0644 (rw-r--r--) so the file is readable by everyone.
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()