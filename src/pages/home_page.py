"""Thin home page delegating UI and state to `features.example`."""

from __future__ import annotations

import solara

from config.env import env
from features.example.components.example_card import ExampleCard


@solara.component
def HomePage() -> None:
    """Render the landing route."""
    with solara.Column(gap="16px", classes=["w-full"]):
        solara.HTML(
            tag="div",
            unsafe_innerHTML=(
                "<h1 class='text-2xl font-bold text-slate-900'>Solara Production Template</h1>"
                f"<p class='mt-1 text-sm text-slate-600'>Đang chạy ở môi trường "
                f"<strong>{env.app_env}</strong> ({env.app_url})</p>"
            ),
        )
        ExampleCard()
