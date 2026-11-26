"""Domain types and enums for the example feature."""

from __future__ import annotations

from enum import StrEnum


class TaskPriority(StrEnum):
    """Priority levels for example tasks."""

    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
