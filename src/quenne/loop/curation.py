"""Data curation and quality filtering."""

from __future__ import annotations

from typing import Any


def curate(frames: list[dict[str, Any]], min_frames: int = 10) -> list[dict[str, Any]]:
    if len(frames) < min_frames:
        return []
    return [f for f in frames if f.get("action") is not None]
