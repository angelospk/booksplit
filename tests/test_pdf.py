"""Tests for PDF chapter extraction."""

from __future__ import annotations

from pathlib import Path

from booksplit.extractors.pdf import PdfExtractor


class TestPdfExtractor:
    """Test suite for PDF extractor."""

    def test_supports_pdf_extension(self) -> None:
        assert PdfExtractor.supports(Path("book.pdf")) is True
        assert PdfExtractor.supports(Path("book.PDF")) is True
        assert PdfExtractor.supports(Path("book.epub")) is False

    def test_extract_returns_chapters(self, sample_pdf: Path) -> None:
        extractor = PdfExtractor()
        chapters = extractor.extract(sample_pdf)
        assert len(chapters) == 3

    def test_chapter_titles_extracted(self, sample_pdf: Path) -> None:
        extractor = PdfExtractor()
        chapters = extractor.extract(sample_pdf)
        titles = [ch.title for ch in chapters]
        assert "Introduction" in titles
        assert "Data Models" in titles
        assert "Storage Engines" in titles

    def test_chapter_indices_sequential(self, sample_pdf: Path) -> None:
        extractor = PdfExtractor()
        chapters = extractor.extract(sample_pdf)
        indices = [ch.index for ch in chapters]
        assert indices == [0, 1, 2]

    def test_chapter_content_not_empty(self, sample_pdf: Path) -> None:
        extractor = PdfExtractor()
        chapters = extractor.extract(sample_pdf)
        for ch in chapters:
            assert len(ch.content.strip()) > 0

    def test_chapter_content_has_title_heading(self, sample_pdf: Path) -> None:
        extractor = PdfExtractor()
        chapters = extractor.extract(sample_pdf)
        for ch in chapters:
            assert ch.content.startswith(f"# {ch.title}")

    def test_chapter_filename_generation(self, sample_pdf: Path) -> None:
        extractor = PdfExtractor()
        chapters = extractor.extract(sample_pdf)
        assert chapters[0].filename() == "00-introduction.md"
        assert chapters[1].filename() == "01-data-models.md"
        assert chapters[2].filename() == "02-storage-engines.md"

    def test_pdf_without_toc_single_chapter(self, tmp_path: Path) -> None:
        """A PDF without TOC should produce a single chapter."""
        import fitz

        pdf_path = tmp_path / "notoc.pdf"
        doc = fitz.open()
        page = doc.new_page()
        page.insert_text((72, 72), "Some content without TOC", fontsize=12)
        doc.save(str(pdf_path))
        doc.close()

        extractor = PdfExtractor()
        chapters = extractor.extract(pdf_path)
        assert len(chapters) >= 1
        assert chapters[0].content.strip() != ""
