from dataclasses import dataclass

from stario import App, Context, Writer

from app.config import Config
from app.features.home.urls import HOME
from app.features.home.views import render


@dataclass(frozen=True, slots=True)
class HomePage:
    """The landing page: one route, one render. Its fields are what it needs."""

    config: Config

    def register(self, app: App) -> None:
        app.add(HOME, self.show)

    async def show(self, c: Context, w: Writer) -> None:
        w.html(render(self.config))
