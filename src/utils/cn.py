"""Tailwind CSS class merging helper."""

from __future__ import annotations


def cn(*classes: str | None | bool) -> str:
    """Merge non-empty CSS class strings while deduplicating tokens in order."""
    seen: dict[str, None] = {}
    for item in classes:
        if not item or isinstance(item, bool):
            continue
        for token in item.split():
            seen.setdefault(token, None)
    return " ".join(seen.keys())
