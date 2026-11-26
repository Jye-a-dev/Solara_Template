"""Async HTTP endpoints for the example feature."""

from __future__ import annotations

from app_types.api import ApiResponse
from features.example.schemas.example_schema import ExampleItem, ExampleItemCreate
from lib.http_client import request_json


async def fetch_example_items() -> ApiResponse[list[ExampleItem]]:
    """Fetch example items from the configured backend API."""
    payload = await request_json("GET", "/examples")
    return ApiResponse[list[ExampleItem]].model_validate(payload)


async def create_example_item(body: ExampleItemCreate) -> ApiResponse[ExampleItem]:
    """Create a new example item on the backend API."""
    payload = await request_json("POST", "/examples", json_body=body.model_dump(mode="json"))
    return ApiResponse[ExampleItem].model_validate(payload)
