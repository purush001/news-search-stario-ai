"""Write the landing page as static files.

    uv run python scripts/export.py [out.html]   one self-contained file (CSS and JS inlined)
    uv run python scripts/export.py --dir OUT    OUT/index.html plus its CSS and JS beside it,
                                                 for hosts with a strict CSP (no inline code)

The file can be opened from disk or put on any static host. The Stario app stays the
source: this script only asks it for its pages through the test client.
"""

import asyncio
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from stario.testing import TestClient  # noqa: E402

from app.main import bootstrap  # noqa: E402

STYLE = re.compile(r'<link rel="stylesheet" href="(/static/[^"]+)"\s*/?>')
SCRIPT = re.compile(r'<script src="(/static/[^"]+)"( defer)?>\s*</script>')


async def export(out: Path) -> None:
    async with TestClient(bootstrap, request_timeout=5) as client:
        html = (await client.get("/")).text
        files = {}
        for href in set(STYLE.findall(html)) | {m[0] for m in SCRIPT.findall(html)}:
            r = await client.get(href)
            assert r.status_code == 200, href
            files[href] = r.text

    html = STYLE.sub(lambda m: f"<style>\n{files[m[1]]}</style>", html)
    # A deferred script runs after parsing: inlined, it moves to the end of <body>.
    deferred = []

    def script(m: re.Match[str]) -> str:
        if m[2]:
            deferred.append(f"<script>\n{files[m[1]]}</script>")
            return ""
        return f"<script>\n{files[m[1]]}</script>"

    html = SCRIPT.sub(script, html)
    html = html.replace("</body>", "".join(deferred) + "</body>")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    print(f"wrote {out} ({len(html):,} bytes)")


async def export_dir(out: Path) -> None:
    async with TestClient(bootstrap, request_timeout=5) as client:
        html = (await client.get("/")).text
        hrefs = set(STYLE.findall(html)) | {m[0] for m in SCRIPT.findall(html)}
        out.mkdir(parents=True, exist_ok=True)
        for href in sorted(hrefs):
            r = await client.get(href)
            assert r.status_code == 200, href
            # /static/css/style.<hash>.css -> style.css, next to index.html
            name = Path(href).name.split(".")[0] + Path(href).suffix
            (out / name).write_text(r.text, encoding="utf-8")
            html = html.replace(f'"{href}"', f'"{name}"')
    (out / "index.html").write_text(html, encoding="utf-8")
    print(f"wrote {out}/index.html and {len(hrefs)} assets")


if __name__ == "__main__":
    args = sys.argv[1:]
    if args[:1] == ["--dir"]:
        asyncio.run(export_dir(Path(args[1])))
    else:
        asyncio.run(export(Path(args[0] if args else "dist/index.html")))
