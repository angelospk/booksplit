"""PDF chapter extractor."""

from __future__ import annotations

from pathlib import Path

import fitz  # pymupdf

from booksplit.extractors.base import BookExtractor, Chapter


class PdfExtractor(BookExtractor):
    """Extract chapters from PDF files using the TOC/outline."""

    extensions = ["pdf"]

    def extract(self, path: Path) -> list[Chapter]:
        """Read a PDF and split by TOC bookmarks.

        Falls back to a single chapter containing entire document text
        if no TOC is found.
        """
        doc = fitz.open(str(path))
        toc = doc.get_toc()  # list of [level, title, page_number]

        if not toc:
            # No TOC: return entire document as one chapter
            all_text = []
            for page in doc:
                all_text.append(page.get_text())
            content = "\n\n".join(all_text).strip()
            title = doc.metadata.get("title", "") or "Full Document"
            doc.close()
            return [Chapter(index=0, title=title, content=f"# {title}\n\n{content}")]

        # Build chapter page ranges from top-level TOC entries
        top_entries = [(t, p) for level, t, p in toc if level == 1]
        if not top_entries:
            # All entries are sub-level; use all of them
            top_entries = [(t, p) for _, t, p in toc]

        chapters: list[Chapter] = []
        total_pages = len(doc)

        for i, (title, start_page) in enumerate(top_entries):
            # End page is one before the next chapter (or last page)
            if i + 1 < len(top_entries):
                end_page = top_entries[i + 1][1] - 1
            else:
                end_page = total_pages

            # Extract text for this page range (pages are 0-indexed in pymupdf)
            page_texts = []
            for pg_num in range(start_page - 1, end_page):
                if 0 <= pg_num < total_pages:
                    page_texts.append(doc[pg_num].get_text())

            content = "\n\n".join(page_texts).strip()
            chapters.append(
                Chapter(index=i, title=title, content=f"# {title}\n\n{content}")
            )

        doc.close()
        return chapters
