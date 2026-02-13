"""Utility helpers for booksplit."""

from __future__ import annotations

import re


def sanitise_filename(title: str, max_len: int = 60) -> str:
    """Turn a chapter title into a filesystem-safe slug.

    >>> sanitise_filename("Chapter 1. Hello, World!")
    'chapter-1-hello-world'
    """
    # Strip non-alphanumeric (keep spaces and hyphens)
    slug = re.sub(r"[^\w\s-]", "", title).strip().lower()
    # Collapse whitespace / hyphens
    slug = re.sub(r"[\s_-]+", "-", slug)
    # Truncate
    if len(slug) > max_len:
        slug = slug[:max_len].rstrip("-")
    return slug or "untitled"
