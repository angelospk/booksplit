"""Tests for EPUB chapter extraction."""

from __future__ import annotations

from pathlib import Path

from booksplit.extractors.epub import EpubExtractor


class TestEpubExtractor:
    """Test suite for EPUB extractor."""

    def test_supports_epub_extension(self, tmp_path: Path) -> None:
        assert EpubExtractor.supports(Path("book.epub")) is True
        assert EpubExtractor.supports(Path("book.EPUB")) is True
        assert EpubExtractor.supports(Path("book.pdf")) is False

    def test_extract_returns_chapters(self, sample_epub: Path) -> None:
        extractor = EpubExtractor()
        chapters = extractor.extract(sample_epub)
        assert len(chapters) == 3

    def test_chapter_titles_extracted(self, sample_epub: Path) -> None:
        extractor = EpubExtractor()
        chapters = extractor.extract(sample_epub)
        titles = [ch.title for ch in chapters]
        assert "Introduction" in titles
        assert "Data Models" in titles
        assert "Storage Engines" in titles

    def test_chapter_indices_sequential(self, sample_epub: Path) -> None:
        extractor = EpubExtractor()
        chapters = extractor.extract(sample_epub)
        indices = [ch.index for ch in chapters]
        assert indices == [0, 1, 2]

    def test_chapter_content_is_markdown(self, sample_epub: Path) -> None:
        extractor = EpubExtractor()
        chapters = extractor.extract(sample_epub)

        # Chapter 1 should have markdown heading
        ch1 = chapters[0]
        assert "# Introduction" in ch1.content

        # Should have emphasis converted
        assert "*introduction*" in ch1.content or "_introduction_" in ch1.content

    def test_chapter_content_preserves_structure(self, sample_epub: Path) -> None:
        extractor = EpubExtractor()
        chapters = extractor.extract(sample_epub)

        # Chapter 2 should have h2 subheading
        ch2 = chapters[1]
        assert "## Relational Model" in ch2.content or "Relational Model" in ch2.content

    def test_chapter_filename_generation(self, sample_epub: Path) -> None:
        extractor = EpubExtractor()
        chapters = extractor.extract(sample_epub)
        filenames = [ch.filename() for ch in chapters]
        assert filenames[0] == "00-introduction.md"
        assert filenames[1] == "01-data-models.md"
        assert filenames[2] == "02-storage-engines.md"

    def test_invalid_file_raises(self, tmp_path: Path) -> None:
        bad_file = tmp_path / "bad.epub"
        bad_file.write_text("not an epub")
        extractor = EpubExtractor()
        import pytest
        with pytest.raises(Exception):
            extractor.extract(bad_file)
