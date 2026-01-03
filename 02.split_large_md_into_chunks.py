#!/usr/bin/env python3
"""Split a large markdown file into multiple files with a fixed number of lines.

Default behavior (no args):
  python main2.py
reads `document.md` and writes chunks of 500 lines into `document_01.md`..`document_13.md`.

You can also pass arguments:
  python main2.py -i myfile.md -s 500 -p document
"""

from __future__ import annotations
import argparse
import math
from pathlib import Path
import sys


def split_file(input_path: Path, chunk_size: int = 500, out_prefix: str = "document") -> int:
    """Split `input_path` into files with `chunk_size` lines each.

    Returns the number of files written.
    """
    if chunk_size <= 0:
        raise ValueError("chunk_size must be a positive integer")

    if not input_path.exists():
        raise FileNotFoundError(f"Input file not found: {input_path}")

    total_lines = 0
    # We'll stream lines and write chunks to avoid using extra memory
    file_index = 0
    out_file = None

    try:
        with input_path.open("r", encoding="utf-8") as src:
            for line in src:
                if total_lines % chunk_size == 0:
                    # close previous if open
                    if out_file is not None:
                        out_file.close()
                    file_index += 1
                    out_name = f"{out_prefix}_{file_index:02d}.md"
                    out_path = input_path.parent / out_name
                    out_file = out_path.open("w", encoding="utf-8")
                out_file.write(line)
                total_lines += 1
    finally:
        if out_file is not None:
            out_file.close()

    # If file empty then no files were written
    if total_lines == 0:
        return 0

    # Compute number of files expected from total_lines
    files_written = math.ceil(total_lines / chunk_size)
    return files_written


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Split a markdown file into multiple files by lines")
    parser.add_argument("-i", "--input", type=Path, default=Path("document.md"), help="input markdown file (default: document.md)")
    parser.add_argument("-s", "--size", type=int, default=500, help="number of lines per output file (default: 500)")
    parser.add_argument("-p", "--prefix", type=str, default="document", help="output filename prefix (default: document)")

    args = parser.parse_args(argv)

    try:
        files = split_file(args.input, chunk_size=args.size, out_prefix=args.prefix)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        return 2

    if files == 0:
        print("No lines found in input file; nothing written.")
    else:
        print(f"Wrote {files} file(s) with up to {args.size} lines each. Example: {args.prefix}_01.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
