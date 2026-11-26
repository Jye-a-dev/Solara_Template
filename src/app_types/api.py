"""Shared generic API response models."""

from __future__ import annotations

from pydantic import BaseModel, Field


class ApiResponse[T](BaseModel):
    """Standard envelope for single-resource API responses."""

    success: bool = True
    message: str = "OK"
    data: T | None = None


class PaginatedResponse[T](BaseModel):
    """Standard envelope for paginated API responses."""

    items: list[T] = Field(default_factory=list)
    total: int = 0
    page: int = 1
    page_size: int = 20
