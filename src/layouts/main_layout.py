"""Primary application shell layout with Tailwind CSS v4 integration."""

from __future__ import annotations

from pathlib import Path
from typing import TYPE_CHECKING

import solara

from config.env import env
from stores.app_store import app_store

if TYPE_CHECKING:
    from collections.abc import Sequence

    from reacton.core import Element

TAILWIND_CSS_PATH = Path(__file__).resolve().parents[2] / "public" / "assets" / "tailwind.css"


@solara.component
def MainLayout(children: Sequence[Element] = ()) -> None:
    """Wrap routed pages with AppBar, Sidebar, and compiled Tailwind CSS."""
    if TAILWIND_CSS_PATH.exists():
        solara.Style(TAILWIND_CSS_PATH)

    with solara.AppLayout(title=app_store.app_title.value):
        with solara.Sidebar(), solara.Column(gap="12px", classes=["p-4"]):
            solara.Markdown("### Điều hướng")
            with solara.Link("/"):
                solara.Button(
                    label="Trang chủ",
                    icon_name="mdi-home-outline",
                    text=True,
                    classes=["w-full", "justify-start"],
                )
            solara.Markdown(
                f"**Môi trường:** `{env.app_env}`  \n"
                f"**Port:** `{env.port}`"
            )
        with solara.Column(classes=["mx-auto", "w-full", "max-w-4xl", "p-6"], gap="20px"):
            for child in children:
                solara.display(child)
