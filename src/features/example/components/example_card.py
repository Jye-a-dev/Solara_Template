"""Interactive example card demonstrating modern Solara patterns."""

from __future__ import annotations

from functools import partial

import solara

from components.ui.app_button import AppButton
from components.ui.app_card import AppCard
from features.example.services.example_service import example_service
from features.example.types.example_types import TaskPriority
from utils.cn import cn


@solara.component
def ExampleCard() -> None:
    """Render a reactive task list with Pydantic v2 form validation."""
    draft_title = solara.use_reactive("")
    selected_priority = solara.use_reactive(TaskPriority.MEDIUM)

    items = example_service.items.value
    error_message = example_service.error_message.value

    completed_count = solara.use_memo(
        lambda: sum(1 for item in items if item.completed),
        [items],
    )

    def handle_submit() -> None:
        if example_service.add_item(draft_title.value, selected_priority.value):
            draft_title.set("")

    with solara.Column(gap="16px", classes=["w-full"]):
        AppCard(
            title="Danh sách tác vụ mẫu (Solara + Pydantic v2)",
            subtitle=f"Hoàn thành: {completed_count}/{len(items)} tác vụ",
            children=[
                solara.Row(
                    gap="12px",
                    classes=["items-center", "flex-wrap"],
                    children=[
                        solara.InputText(
                            label="Tên tác vụ mới (tối thiểu 2 ký tự)",
                            value=draft_title,
                            on_value=lambda _val: example_service.clear_error(),
                            continuous_update=True,
                            classes=["flex-1", "min-w-60"],
                        ),
                        solara.Select(
                            label="Độ ưu tiên",
                            value=selected_priority,
                            values=list(TaskPriority),
                            classes=["w-40"],
                        ),
                        AppButton(
                            label="Thêm tác vụ",
                            icon_name="mdi-plus-circle-outline",
                            on_click=handle_submit,
                        ),
                    ],
                ),
            ],
        )

        if error_message:
            solara.Error(label=error_message)

        with solara.Column(gap="8px"):
            for item in items:
                row_classes = cn(
                    "flex items-center justify-between rounded-lg border px-4 py-3 transition",
                    "border-emerald-200 bg-emerald-50/60"
                    if item.completed
                    else "border-slate-200 bg-white",
                ).split()
                with solara.Row(classes=row_classes, gap="12px"):
                    solara.Checkbox(
                        label=f"[{item.priority.upper()}] {item.title}",
                        value=item.completed,
                        on_value=partial(_on_checkbox_toggle, item.id),
                    )
                    AppButton(
                        label="Xong" if item.completed else "Đánh dấu",
                        icon_name="mdi-check-circle" if item.completed else "mdi-circle-outline",
                        color="success" if item.completed else "secondary",
                        outlined=not item.completed,
                        on_click=partial(example_service.toggle_item, item.id),
                    )


def _on_checkbox_toggle(target_id: str, _checked: bool) -> None:
    example_service.toggle_item(target_id)
