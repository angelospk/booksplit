# booksplit

Split book files (EPUB, PDF) into per-chapter markdown files.

## Installation

```bash
pip install .
```

Or for development:

```bash
pip install -e ".[dev]"
```

## Usage

```bash
# Split an EPUB into markdown chapters
booksplit book.epub

# Specify output directory
booksplit book.epub -o my-chapters/

# Split a PDF
booksplit textbook.pdf -o chapters/

# Output as plain text instead of markdown
booksplit book.epub -f txt
```

### Output

Files are named by chapter number and title:

```
chapters/
├── 00-introduction.md
├── 01-data-models.md
├── 02-storage-engines.md
└── ...
```

## Supported Formats

| Format | Engine | Notes |
|--------|--------|-------|
| EPUB   | ebooklib + html2text | Full markdown with formatting |
| PDF    | pymupdf | Splits by TOC bookmarks; plain text extraction |

## Development

```bash
# Run tests
python -m pytest tests/ -v

# Run with coverage
python -m pytest tests/ --cov=booksplit
```

## License

MIT
