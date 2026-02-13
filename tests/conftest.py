"""conftest.py — shared fixtures for booksplit tests."""

from __future__ import annotations

import io
import zipfile
from pathlib import Path

import pytest

FIXTURES_DIR = Path(__file__).parent / "fixtures"


@pytest.fixture
def fixtures_dir() -> Path:
    return FIXTURES_DIR


@pytest.fixture
def sample_epub(tmp_path: Path) -> Path:
    """Create a minimal valid EPUB with 3 chapters."""
    epub_path = tmp_path / "sample.epub"

    container_xml = """<?xml version="1.0" encoding="UTF-8"?>
<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container">
  <rootfiles>
    <rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/>
  </rootfiles>
</container>"""

    content_opf = """<?xml version="1.0" encoding="UTF-8"?>
<package xmlns="http://www.idpf.org/2007/opf" unique-identifier="uid" version="3.0">
  <metadata xmlns:dc="http://purl.org/dc/elements/1.1/">
    <dc:title>Test Book</dc:title>
    <dc:identifier id="uid">test-book-123</dc:identifier>
    <dc:language>en</dc:language>
  </metadata>
  <manifest>
    <item id="ch1" href="ch01.xhtml" media-type="application/xhtml+xml"/>
    <item id="ch2" href="ch02.xhtml" media-type="application/xhtml+xml"/>
    <item id="ch3" href="ch03.xhtml" media-type="application/xhtml+xml"/>
    <item id="toc" href="toc.ncx" media-type="application/x-dtbncx+xml"/>
  </manifest>
  <spine toc="toc">
    <itemref idref="ch1"/>
    <itemref idref="ch2"/>
    <itemref idref="ch3"/>
  </spine>
</package>"""

    toc_ncx = """<?xml version="1.0" encoding="UTF-8"?>
<ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" version="2005-1">
  <head><meta name="dtb:uid" content="test-book-123"/></head>
  <docTitle><text>Test Book</text></docTitle>
  <navMap>
    <navPoint id="np1" playOrder="1">
      <navLabel><text>Introduction</text></navLabel>
      <content src="ch01.xhtml"/>
    </navPoint>
    <navPoint id="np2" playOrder="2">
      <navLabel><text>Data Models</text></navLabel>
      <content src="ch02.xhtml"/>
    </navPoint>
    <navPoint id="np3" playOrder="3">
      <navLabel><text>Storage Engines</text></navLabel>
      <content src="ch03.xhtml"/>
    </navPoint>
  </navMap>
</ncx>"""

    ch1 = """<?xml version="1.0" encoding="UTF-8"?>
<html xmlns="http://www.w3.org/1999/xhtml">
<head><title>Chapter 1</title></head>
<body>
<h1>Introduction</h1>
<p>This is the <em>introduction</em> to the book.</p>
<p>It has multiple paragraphs with <strong>bold</strong> text.</p>
<ul>
  <li>First point</li>
  <li>Second point</li>
</ul>
</body>
</html>"""

    ch2 = """<?xml version="1.0" encoding="UTF-8"?>
<html xmlns="http://www.w3.org/1999/xhtml">
<head><title>Chapter 2</title></head>
<body>
<h1>Data Models</h1>
<p>Relational versus document databases.</p>
<h2>Relational Model</h2>
<p>The relational model represents data as tables.</p>
<blockquote><p>This is an important quote about data models.</p></blockquote>
</body>
</html>"""

    ch3 = """<?xml version="1.0" encoding="UTF-8"?>
<html xmlns="http://www.w3.org/1999/xhtml">
<head><title>Chapter 3</title></head>
<body>
<h1>Storage Engines</h1>
<p>Log-structured and page-oriented storage engines.</p>
<pre><code>SELECT * FROM users WHERE id = 1;</code></pre>
</body>
</html>"""

    with zipfile.ZipFile(epub_path, "w", zipfile.ZIP_DEFLATED) as zf:
        # mimetype must be first entry, uncompressed
        zf.writestr("mimetype", "application/epub+zip", compress_type=zipfile.ZIP_STORED)
        zf.writestr("META-INF/container.xml", container_xml)
        zf.writestr("OEBPS/content.opf", content_opf)
        zf.writestr("OEBPS/toc.ncx", toc_ncx)
        zf.writestr("OEBPS/ch01.xhtml", ch1)
        zf.writestr("OEBPS/ch02.xhtml", ch2)
        zf.writestr("OEBPS/ch03.xhtml", ch3)

    return epub_path


@pytest.fixture
def sample_pdf(tmp_path: Path) -> Path:
    """Create a minimal PDF with 3 chapters using pymupdf."""
    import fitz  # pymupdf

    pdf_path = tmp_path / "sample.pdf"
    doc = fitz.open()

    chapters = [
        ("Introduction", "This is the introduction to the book.\nIt has multiple paragraphs."),
        ("Data Models", "Relational versus document databases.\nThe relational model represents data as tables."),
        ("Storage Engines", "Log-structured and page-oriented storage engines.\nB-trees are the most common."),
    ]

    toc = []
    for i, (title, body) in enumerate(chapters):
        page = doc.new_page()
        # Title
        page.insert_text((72, 72), title, fontsize=24, fontname="helv")
        # Body
        page.insert_text((72, 120), body, fontsize=12, fontname="helv")
        toc.append([1, title, i + 1])  # level, title, page (1-indexed)

    doc.set_toc(toc)
    doc.save(str(pdf_path))
    doc.close()

    return pdf_path
