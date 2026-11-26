"""Fallback 404 page for unmatched routes."""

from __future__ import annotations

import solara

from components.ui.app_button import AppButton


@solara.component
def NotFoundPage() -> None:
    """Render a clean 404 view with a link back to home."""
    with solara.Column(gap="16px", classes=["items-start", "py-10"]):
        solara.HTML(
            tag="h1",
            unsafe_innerHTML="404 — Không tìm thấy trang",
            classes=["text-2xl", "font-bold", "text-slate-900"],
        )
        solara.Markdown("Đường dẫn bạn truy cập không tồn tại hoặc đã được di chuyển.")
        with solara.Link("/"):
            AppButton(label="Quay về trang chủ", icon_name="mdi-arrow-left")
