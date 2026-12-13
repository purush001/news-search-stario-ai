import re

from app.config import Config


async def test_home_renders(client):
    r = await client.get("/")
    assert r.status_code == 200
    assert r.headers.get("content-type").startswith("text/html")
    html = r.text
    assert "<h1>Find the news. Approve three. Get the posts.</h1>" in html
    for anchor in ("research", "approve", "draft", "keys", "run"):
        assert f'id="{anchor}"' in html, anchor
        assert f'href="#{anchor}"' in html, anchor
    assert "npm run dev:mock" in html
    assert Config().repo_url in html


async def test_assets_are_served(client):
    html = (await client.get("/")).text
    hrefs = re.findall(r'(?:href|src)="(/static/[^"]+)"', html)
    assert len(hrefs) == 3
    for href in hrefs:
        r = await client.get(href)
        assert r.status_code == 200, href


async def test_security_headers(client):
    r = await client.get("/")
    assert r.headers.get("x-content-type-options") == "nosniff"
    assert r.headers.get("x-frame-options") == "DENY"


async def test_unknown_path_is_404(client):
    r = await client.get("/nope")
    assert r.status_code == 404


async def test_app_link_only_when_configured(client, monkeypatch):
    assert "Open the app" not in (await client.get("/")).text

    from app.features.home.views import render
    from stario.markup import render as to_html

    html = to_html(render(Config(app_url="https://example.test")))
    assert 'href="https://example.test"' in html
    assert "Open the app" in html
