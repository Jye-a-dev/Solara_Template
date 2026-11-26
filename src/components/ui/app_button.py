"""Reusable primary/secondary button component."""

from __future__ import annotations

from typing import TYPE_CHECKING

import solara

from utils.cn import cn

if TYPE_CHECKING:
    from collections.abc import Callable


@solara.component
def AppButton(
    label: str,
    on_click: Callable[[], None] | None = None,
    *,
    icon_name: str | None = None,
    color: str = "primary",
    outlined: bool = False,
    disabled: bool = False,
    class_name: str = "",
) -> None:
    """Render a Solara button with consistent Tailwind utility classes."""
    classes = cn("rounded-lg font-medium tracking-wide", class_name).split()
    solara.Button(
        label=label,
        on_click=on_click,
        icon_name=icon_name,
        color=color,
        outlined=outlined,
        disabled=disabled,
        classes=classes,
    )
