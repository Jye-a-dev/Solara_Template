"""Reusable card container component."""

from __future__ import annotations

from typing import TYPE_CHECKING

import solara

from utils.cn import cn

if TYPE_CHECKING:
    from collections.abc import Sequence

    from reacton.core import Element


@solara.component
def AppCard(
    title: str,
    subtitle: str | None = None,
    *,
    children: Sequence[Element] = (),
    class_name: str = "",
) -> None:
    """Render a styled card wrapper with optional subtitle and child elements."""
    wrapper_classes = cn(
        "rounded-xl border border-slate-200 bg-white p-6 shadow-sm",
        class_name,
    ).split()
    with solara.Column(classes=wrapper_classes, gap="12px"):
        with solara.Column(gap="4px"):
            solara.HTML(
                tag="h2",
                unsafe_innerHTML=title,
                classes=["text-lg", "font-semibold", "text-slate-900"],
            )
            if subtitle:
                solara.HTML(
                    tag="p",
                    unsafe_innerHTML=subtitle,
                    classes=["text-sm", "text-slate-500"],
                )
        for child in children:
            solara.display(child)
