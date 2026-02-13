"""Core types for booksplit."""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class Chapter:
    """A single chapter extracted from a book."""

    index: int
    title: str
    content: str  # markdown text

    def filename(self, ext: str = "md") -> str:
        """Generate a sanitised filename for this chapter."""
        from booksplit.utils import sanitise_filename

        slug = sanitise_filename(self.title)
        return f"{self.index:02d}-{slug}.{ext}"


class BookExtractor(ABC):
    """Abstract base for format-specific extractors."""

    # File extensions this extractor handles
    extensions: list[str] = field(default_factory=list)

    @abstractmethod
    def extract(self, path: Path) -> list[Chapter]:
        """Extract chapters from *path* and return them in reading order."""
        ...

    @classmethod
    def supports(cls, path: Path) -> bool:
        """Return True if this extractor can handle the given file."""
        return path.suffix.lower().lstrip(".") in cls.extensions
