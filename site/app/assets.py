from pathlib import Path

from stario import Assets

ASSETS = Assets(Path(__file__).resolve().parents[1] / "static", url_prefix="/static")
STYLE_CSS = ASSETS.href("css/style.css")
# Loaded in <head> without defer, so the saved theme applies before the first paint.
THEME_JS = ASSETS.href("js/theme.js")
# The copy button on code blocks.
SITE_JS = ASSETS.href("js/site.js")
