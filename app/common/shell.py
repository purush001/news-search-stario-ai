from stario import h
from stario.markup import HtmlElement, svg

from app.assets import SITE_JS, STYLE_CSS, THEME_JS

DESCRIPTION = (
    "News Search AI reads the last day of news, proposes ten story ideas, and drafts "
    "LinkedIn and X posts for the three you approve."
)

# Header links: a label and a short line under it, each pointing at a section.
NAV = (
    ("#research", "Research", "Ten story ideas"),
    ("#approve", "Approve", "Pick exactly three"),
    ("#draft", "Draft", "LinkedIn and X"),
    ("#keys", "Keys", "Stay on the server"),
    ("#run", "Run", "Local or Vercel"),
)


def logo(size: int = 28) -> HtmlElement:
    """A folded page with a spark: the mark of the app. Drawn here, no image file."""
    return svg.Svg(
        {
            "class": "logo",
            "width": str(size),
            "height": str(size),
            "viewBox": "0 0 32 32",
            "aria-hidden": "true",
        },
        svg.Rect({"x": "4", "y": "6", "width": "20", "height": "22", "rx": "3", "class": "logo-page"}),
        svg.Path({"d": "M8 12h12M8 16h12M8 20h8", "class": "logo-lines"}),
        svg.Path(
            {"d": "M26 3l1.4 3.6L31 8l-3.6 1.4L26 13l-1.4-3.6L21 8l3.6-1.4z", "class": "logo-spark"}
        ),
    )


def github_icon() -> HtmlElement:
    return svg.Svg(
        {"width": "22", "height": "22", "viewBox": "0 0 16 16", "aria-hidden": "true"},
        svg.Path(
            {
                "fill": "currentColor",
                "d": "M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 "
                "0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13"
                "-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07"
                "-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2"
                "-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27.68 0 1.36.09 2 "
                ".27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 "
                "0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 "
                ".21.15.46.55.38A8.013 8.013 0 0016 8c0-4.42-3.58-8-8-8z",
            }
        ),
    )


def header(repo_url: str) -> HtmlElement:
    return h.Header(
        {"class": "site-header"},
        h.Div(
            {"class": "header-inner"},
            h.A({"class": "brand", "href": "./"}, logo(), h.Span("News Search AI")),
            h.Nav(
                {"class": "site-nav", "aria-label": "Sections"},
                [
                    h.A({"href": href}, h.Span({"class": "nav-label"}, label), h.Span({"class": "nav-sub"}, sub))
                    for href, label, sub in NAV
                ],
            ),
            h.A({"class": "gh", "href": repo_url, "aria-label": "Source on GitHub"}, github_icon()),
        ),
    )


def footer(repo_url: str) -> HtmlElement:
    return h.Footer(
        {"class": "site-footer"},
        h.Div(
            {"class": "footer-inner"},
            h.P(
                {"class": "made"},
                "News Search AI, with a page built on ",
                h.A({"href": "https://stario.dev"}, "Stario"),
                ".",
            ),
            h.Nav(
                {"class": "footer-nav", "aria-label": "Footer"},
                [h.A({"href": href}, label) for href, label, _ in NAV],
                h.A({"href": repo_url}, "GitHub"),
            ),
            h.Label(
                {"class": "theme", "title": "Toggle theme"},
                h.Input({"type": "checkbox", "id": "theme-toggle", "aria-label": "Toggle dark mode"}),
                h.Span({"class": "theme-icon", "aria-hidden": "true"}),
                h.Span("Theme"),
            ),
        ),
    )


def page(title: str, body: HtmlElement, repo_url: str) -> HtmlElement:
    """The document around a page body."""
    return h.HtmlDocument(
        {"lang": "en"},
        h.Head(
            h.Meta({"charset": "utf-8"}),
            h.Meta({"name": "viewport", "content": "width=device-width, initial-scale=1"}),
            h.Meta({"name": "color-scheme", "content": "light dark"}),
            h.Title(title),
            h.Meta({"name": "description", "content": DESCRIPTION}),
            h.Meta({"property": "og:type", "content": "website"}),
            h.Meta({"property": "og:title", "content": title}),
            h.Meta({"property": "og:description", "content": DESCRIPTION}),
            h.Link({"rel": "stylesheet", "href": STYLE_CSS}),
            h.Script({"src": THEME_JS}),
            h.Script({"src": SITE_JS, "defer": True}),
        ),
        h.Body(header(repo_url), h.Div({"class": "wrap"}, body), footer(repo_url)),
    )
