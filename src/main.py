"""Solara application entry point defining root routing and shell layout."""

from __future__ import annotations

import solara

from layouts.main_layout import MainLayout
from pages.home_page import HomePage
from pages.not_found_page import NotFoundPage

routes = [
    solara.Route(path="/", component=HomePage, label="Trang chủ"),
    solara.Route(path="*", component=NotFoundPage, label="404"),
]


@solara.component
def Page() -> None:
    """Root Solara page component."""
    route, _ = solara.use_route()
    solara.Title("Solara Production Template")
    with MainLayout():
        if route is not None and route.component is not None:
            route.component()
        else:
            NotFoundPage()
