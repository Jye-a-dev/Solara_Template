"""Global reactive state shared across routes and features."""

from __future__ import annotations

import solara


class AppStore:
    """Global reactive signals for shell UI state."""

    sidebar_open: solara.Reactive[bool] = solara.reactive(True)
    app_title: solara.Reactive[str] = solara.reactive("Solara Production Template")


app_store = AppStore()
