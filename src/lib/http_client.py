"""Configured asynchronous HTTP client."""

from __future__ import annotations

from contextlib import asynccontextmanager
from typing import TYPE_CHECKING

import httpx

from config.env import env

if TYPE_CHECKING:
    from collections.abc import AsyncIterator


class HttpClientError(Exception):
    """Raised when an upstream HTTP request fails."""

    def __init__(self, message: str, status_code: int | None = None) -> None:
        super().__init__(message)
        self.status_code = status_code


@asynccontextmanager
async def get_http_client() -> AsyncIterator[httpx.AsyncClient]:
    """Yield a preconfigured httpx.AsyncClient bound to `env.api_base_url`."""
    async with httpx.AsyncClient(
        base_url=env.api_base_url,
        timeout=httpx.Timeout(15.0, connect=5.0),
        headers={"Accept": "application/json"},
    ) as client:
        yield client


async def request_json[T](
    method: str,
    url: str,
    *,
    json_body: dict[str, object] | None = None,
) -> dict[str, object]:
    """Execute an HTTP request and return decoded JSON with normalized error handling."""
    try:
        async with get_http_client() as client:
            response = await client.request(method=method, url=url, json=json_body)
            response.raise_for_status()
            payload = response.json()
            if not isinstance(payload, dict):
                raise HttpClientError("Unexpected JSON payload type from server.")
            return payload
    except httpx.HTTPStatusError as exc:
        raise HttpClientError(
            f"HTTP {exc.response.status_code} error while calling {url}",
            status_code=exc.response.status_code,
        ) from exc
    except httpx.RequestError as exc:
        raise HttpClientError(f"Network error while calling {url}: {exc}") from exc
