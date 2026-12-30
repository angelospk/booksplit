# booksplit

Python CLI and library that splits EPUB and PDF books into per-chapter Markdown (`.md`) or plain text (`.txt`) files. Useful when feeding book chapters into note-taking tools or LLMs.

## Installation

Requires Python 3.10+.

```bash
pip install .
```

For development (includes `pytest` and `pytest-cov`):

```bash
pip install -e ".[dev]"
```

## CLI Usage

```bash
# Split an EPUB into ./chapters/ as Markdown (default)
booksplit book.epub

# Choose an output directory
booksplit book.epub -o my-chapters/

# Split a PDF by its TOC bookmarks
booksplit textbook.pdf -o chapters/

# Output plain text instead of Markdown
booksplit book.epub -f txt
```

### Options

| Flag | Default | Description |
| :--- | :--- | :--- |
| `input` | (required) | Path to the `.epub` or `.pdf` file |
| `-o`, `--output` | `./chapters/` | Output directory for chapter files |
| `-f`, `--format` | `md` | Output format: `md` or `txt` |

Generated files are numbered and slugified from chapter titles:

```
chapters/
├── 00-introduction.md
├── 01-data-models.md
└── 02-storage-engines.md
```

## Python API

```python
from pathlib import Path
from booksplit.splitter import split_book

written_files = split_book(Path("book.epub"), Path("chapters"), fmt="md")
```

## Supported Formats

| Format | Extractor | Notes |
| :--- | :--- | :--- |
| EPUB | `ebooklib` + `beautifulsoup4` + `html2text` | Preserves headings and Markdown formatting |
| PDF | `pymupdf` | Splits using PDF TOC bookmarks and extracts text |

## Development

```bash
python -m pytest tests/ -v
python -m pytest tests/ --cov=booksplit
```

## License

MIT. See [LICENSE](LICENSE).
