"""Reactive state and business logic for the example feature."""

from __future__ import annotations

from uuid import uuid4

import solara
from pydantic import ValidationError

from features.example.schemas.example_schema import ExampleItem, ExampleItemCreate
from features.example.types.example_types import TaskPriority


class ExampleService:
    """Manages reactive task items and form validation state."""

    items: solara.Reactive[list[ExampleItem]] = solara.reactive(
        [
            ExampleItem(
                id="seed-1",
                title="Kiểm tra biến môi trường .env",
                priority=TaskPriority.HIGH,
                completed=True,
            ),
            ExampleItem(
                id="seed-2",
                title="Xây dựng feature mới trong src/features/",
                priority=TaskPriority.MEDIUM,
                completed=False,
            ),
        ]
    )
    error_message: solara.Reactive[str | None] = solara.reactive(None)

    def add_item(self, raw_title: str, priority: TaskPriority = TaskPriority.MEDIUM) -> bool:
        """Validate input via Pydantic v2 and append a new item on success."""
        try:
            validated = ExampleItemCreate(title=raw_title, priority=priority)
        except ValidationError as exc:
            first_error = exc.errors()[0]["msg"] if exc.errors() else "Dữ liệu không hợp lệ."
            self.error_message.set(first_error)
            return False

        new_item = ExampleItem(
            id=str(uuid4()),
            title=validated.title,
            priority=validated.priority,
            completed=False,
        )
        self.items.set([*self.items.value, new_item])
        self.error_message.set(None)
        return True

    def toggle_item(self, item_id: str) -> None:
        """Toggle completion status of an item by ID."""
        updated = [
            item.model_copy(update={"completed": not item.completed})
            if item.id == item_id
            else item
            for item in self.items.value
        ]
        self.items.set(updated)

    def clear_error(self) -> None:
        """Reset validation error message."""
        self.error_message.set(None)


example_service = ExampleService()
