"""Splitter orchestrator — dispatches to the right extractor and writes files."""

from __future__ import annotations

from pathlib import Path

from booksplit.extractors.base import Chapter
from booksplit.extractors.epub import EpubExtractor
from booksplit.extractors.pdf import PdfExtractor

# Registry of available extractors
_EXTRACTORS = [EpubExtractor, PdfExtractor]


def split_book(
    input_path: Path,
    output_dir: Path,
    fmt: str = "md",
) -> list[Path]:
    """Split a book file into per-chapter files.

    Args:
        input_path: Path to the book file.
        output_dir: Directory to write chapter files into.
        fmt: Output format extension (default: "md").

    Returns:
        List of paths to generated chapter files.

    Raises:
        ValueError: If the file format is not supported.
        FileNotFoundError: If the input file does not exist.
    """
    input_path = Path(input_path)
    output_dir = Path(output_dir)

    if not input_path.exists():
        raise FileNotFoundError(f"File not found: {input_path}")

    # Find a matching extractor
    extractor_cls = None
    for cls in _EXTRACTORS:
        if cls.supports(input_path):
            extractor_cls = cls
            break

    if extractor_cls is None:
        raise ValueError(
            f"Unsupported format: {input_path.suffix}. "
            f"Supported: {', '.join(e for cls in _EXTRACTORS for e in cls.extensions)}"
        )

    # Extract chapters
    extractor = extractor_cls()
    chapters = extractor.extract(input_path)

    # Write output files
    output_dir.mkdir(parents=True, exist_ok=True)
    written: list[Path] = []

    for ch in chapters:
        filepath = output_dir / ch.filename(fmt)
        filepath.write_text(ch.content, encoding="utf-8")
        written.append(filepath)

    return written
