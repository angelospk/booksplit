"""booksplit CLI entry point.

Usage:
    booksplit <input_file> [-o output_dir] [-f format]

Examples:
    booksplit book.epub
    booksplit book.pdf -o chapters/
    booksplit book.epub -o my-notes/ -f txt
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from booksplit.splitter import split_book


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="booksplit",
        description="Split a book (EPUB, PDF) into per-chapter markdown files.",
    )
    parser.add_argument(
        "input",
        type=Path,
        help="Path to the book file (EPUB or PDF).",
    )
    parser.add_argument(
        "-o", "--output",
        type=Path,
        default=None,
        help="Output directory (default: ./chapters/).",
    )
    parser.add_argument(
        "-f", "--format",
        type=str,
        default="md",
        choices=["md", "txt"],
        help="Output file format (default: md).",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    input_path: Path = args.input
    if not input_path.exists():
        print(f"Error: file not found: {input_path}", file=sys.stderr)
        return 1

    output_dir: Path = args.output or Path("./chapters")

    try:
        written = split_book(input_path, output_dir, fmt=args.format)
    except (ValueError, FileNotFoundError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    for fp in written:
        print(f"  ✓ {fp.name}")

    print(f"\n{len(written)} chapters written to {output_dir}/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
