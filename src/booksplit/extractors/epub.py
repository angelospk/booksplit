"""EPUB chapter extractor."""

from __future__ import annotations

from pathlib import Path

import ebooklib
from ebooklib import epub
from bs4 import BeautifulSoup
import html2text

from booksplit.extractors.base import BookExtractor, Chapter


class EpubExtractor(BookExtractor):
    """Extract chapters from EPUB files using ebooklib + html2text."""

    extensions = ["epub"]

    def __init__(self) -> None:
        self._converter = html2text.HTML2Text()
        self._converter.body_width = 0  # no line wrapping
        self._converter.unicode_snob = True
        self._converter.images_to_alt = True
        self._converter.protect_links = True
        self._converter.single_line_break = False
        self._converter.mark_code = True

    def extract(self, path: Path) -> list[Chapter]:
        """Read an EPUB and return one Chapter per spine document."""
        book = epub.read_epub(str(path), options={"ignore_ncx": False})

        chapters: list[Chapter] = []
        index = 0

        for item in book.get_items_of_type(ebooklib.ITEM_DOCUMENT):
            html_body = item.get_body_content()
            if not html_body:
                continue

            html_str = html_body.decode("utf-8", errors="replace")
            soup = BeautifulSoup(html_str, "html.parser")

            # Skip near-empty or boilerplate pages
            text = soup.get_text(strip=True)
            if len(text) < 50:
                continue

            # Extract title from first <h1>
            h1 = soup.find("h1")
            title = h1.get_text(strip=True) if h1 else f"Chapter {index + 1}"

            # Convert to markdown
            md = self._converter.handle(str(soup))
            # Clean up excessive blank lines
            import re
            md = re.sub(r"\n{4,}", "\n\n\n", md)

            chapters.append(Chapter(index=index, title=title, content=md))
            index += 1

        return chapters
