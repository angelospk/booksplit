"""Tests for the CLI and splitter orchestrator."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

from booksplit.splitter import split_book


class TestSplitter:
    """Test the split_book orchestrator."""

    def test_split_epub(self, sample_epub: Path, tmp_path: Path) -> None:
        out_dir = tmp_path / "out"
        split_book(sample_epub, out_dir)
        files = sorted(out_dir.glob("*.md"))
        assert len(files) == 3
        assert files[0].name == "00-introduction.md"

    def test_split_pdf(self, sample_pdf: Path, tmp_path: Path) -> None:
        out_dir = tmp_path / "out"
        split_book(sample_pdf, out_dir)
        files = sorted(out_dir.glob("*.md"))
        assert len(files) == 3

    def test_split_creates_output_dir(self, sample_epub: Path, tmp_path: Path) -> None:
        out_dir = tmp_path / "new" / "nested" / "dir"
        split_book(sample_epub, out_dir)
        assert out_dir.exists()
        assert len(list(out_dir.glob("*.md"))) == 3

    def test_split_unsupported_format(self, tmp_path: Path) -> None:
        bad = tmp_path / "book.xyz"
        bad.write_text("nope")
        import pytest
        with pytest.raises(ValueError, match="Unsupported"):
            split_book(bad, tmp_path / "out")


class TestCLI:
    """Test CLI entry point."""

    def test_cli_help(self) -> None:
        result = subprocess.run(
            [sys.executable, "-m", "booksplit.cli", "--help"],
            capture_output=True, text=True,
        )
        assert result.returncode == 0
        assert "usage" in result.stdout.lower() or "booksplit" in result.stdout.lower()

    def test_cli_epub_split(self, sample_epub: Path, tmp_path: Path) -> None:
        out_dir = tmp_path / "cli_out"
        result = subprocess.run(
            [sys.executable, "-m", "booksplit.cli", str(sample_epub), "-o", str(out_dir)],
            capture_output=True, text=True,
        )
        assert result.returncode == 0
        files = sorted(out_dir.glob("*.md"))
        assert len(files) == 3

    def test_cli_missing_file(self, tmp_path: Path) -> None:
        result = subprocess.run(
            [sys.executable, "-m", "booksplit.cli", str(tmp_path / "nonexistent.epub")],
            capture_output=True, text=True,
        )
        assert result.returncode != 0
