# News Search AI: landing page

The landing page for [News Search AI](https://github.com/purush001/news-search-ai), written
with [Stario](https://stario.dev), a small Python web framework where routes are values,
handlers write the response, and HTML is Python. The app itself (Vite + React + Node) lives
in its own repository; this one is only the page.

## Run it

Requires Python 3.12+ and [uv](https://docs.astral.sh/uv/).

```bash
uv sync
uv run python -m app.main     # http://127.0.0.1:8000
uv run pytest                 # page, assets, headers, 404
```

Stario reads `STARIO_HOST` and `STARIO_PORT` for where to listen. The page reads two
optional settings:

- `REPO_URL`: where "Source on GitHub" points (default: the news-search-ai repository).
- `APP_URL`: the address of a deployed copy of the app. When set, "Where to go" gains an
  "Open the app" link.

## Live page

Every push to `main` runs the tests, exports the page and publishes it to GitHub Pages
(`.github/workflows/pages.yml`): https://purush001.github.io/news-search-stario-ai/

## Vercel

`vercel.json` installs Stario, runs `scripts/export.py` and serves `dist/` as a static site.
Import the repository in Vercel with the default settings; no environment variables are needed.

## One static file

```bash
uv run python scripts/export.py dist/index.html
```

writes the page as a single HTML file with its CSS and JavaScript inlined, for any static
host or for opening from disk.

## Layout

```
app/main.py                    bootstrap: middleware, assets, one line per page
app/config.py                  settings, read from env vars
app/common/shell.py            the document: head, header, footer, theme toggle
app/features/home/             urls.py (the Route), views.py (render), handlers.py (the page)
static/css/style.css           light and dark themes
static/js/theme.js, site.js    theme toggle and the copy button
tests/                         Stario test client
scripts/export.py              static export
```
