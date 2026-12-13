import asyncio

from stario import App, Span, serve
from stario.http import same_origin, security_headers

from app.assets import ASSETS
from app.config import Config
from app.features.home.handlers import HomePage


async def bootstrap(app: App, span: Span):
    """Build the shared objects, register the pages, and run until shutdown."""
    config = Config.from_env()
    app.use("/", same_origin(), security_headers())
    span.attrs(await ASSETS.attach(app))

    # pages
    HomePage(config).register(app)
    yield


if __name__ == "__main__":
    asyncio.run(serve(bootstrap))
