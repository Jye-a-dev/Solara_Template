"""Pydantic v2 validation schemas for the example feature."""

from __future__ import annotations

from pydantic import BaseModel, Field, field_validator

from features.example.types.example_types import TaskPriority


class ExampleItemCreate(BaseModel):
    """Payload validated when creating a new example task."""

    title: str = Field(min_length=2, max_length=80)
    priority: TaskPriority = TaskPriority.MEDIUM

    @field_validator("title", mode="before")
    @classmethod
    def strip_title(cls, value: object) -> object:
        if isinstance(value, str):
            return value.strip()
        return value


class ExampleItem(BaseModel):
    """Domain model representing an example task item."""

    id: str
    title: str
    priority: TaskPriority = TaskPriority.MEDIUM
    completed: bool = False
