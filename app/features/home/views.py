"""Views: a Config in, the landing page out. A view never changes state and never fetches."""

from stario import h
from stario.markup import HtmlElement, svg

from app.common.shell import page
from app.config import Config

# The commands in "Run it", one line each. A line that starts with "#" is a comment.
RUN_LINES = (
    "# Node 22",
    "npm install",
    "npm run dev          # Vite + API on http://127.0.0.1:5173",
    "",
    "# Offline, against mock OpenAI and SerpAPI servers",
    "npm run dev:mock",
    "",
    "# Production: serves dist/ and the API on :4173",
    "npm run build && npm start",
)

# The ten ideas in the hero picture: (category, headline). Three are approved.
SAMPLE_IDEAS = (
    ("Oracle", "Database release adds vector search to the free tier", True),
    ("PeopleSoft", "Update image brings a new self-service fluid page", False),
    ("General", "Chip makers report record quarter on AI demand", True),
    ("Oracle", "Cloud region opens with sovereign controls", False),
    ("General", "Open model tops coding benchmark", True),
    ("PeopleSoft", "Payroll tax update lands for the new year", False),
)

STEPS = (
    (
        "research",
        "1",
        "Research",
        "Ten story ideas from the news you missed",
        (
            "Fifteen searches run over Google News: five on Oracle, four on PeopleSoft, six on "
            "general tech. Results are filtered by their real publication date, so only stories "
            "inside your window count: the past 24 hours, or everything since your last complete run.",
            "The research agent proposes ten ideas, two Oracle, two PeopleSoft and six general. "
            "Every idea carries a dated source. Repeats are dropped, and if a category comes up "
            "short you can widen the window for just that category.",
        ),
    ),
    (
        "approve",
        "2",
        "Approve",
        "You pick exactly three",
        (
            "Nothing is written until you choose. Read the ten ideas, open their sources, add "
            "editorial notes, and approve three.",
        ),
    ),
    (
        "draft",
        "3",
        "Draft",
        "LinkedIn and X, at the same time",
        (
            "Two agents draft at once. Each draft is generated, checked, repaired up to four times, "
            "and given an independent review of its opening line.",
            "LinkedIn posts get their source links appended by the server, plus an optional call to "
            "action. X threads have the tweet count you set, from 1 to 25, measured with real "
            "280-character weighting: links count 23, emoji and CJK count 2.",
        ),
    ),
)

KEY_FACTS = (
    "You type your OpenAI and SerpAPI keys into masked fields. The browser sends each key once.",
    "The server checks each key with a free call, then keeps it in memory behind an HttpOnly, "
    "SameSite=Strict session cookie.",
    "Keys are never sent back, logged, stored in the browser, or bundled into the app.",
    "Restarting the server forgets them. The only thing the browser keeps is the time of your last run.",
)


def hero_picture() -> HtmlElement:
    """Six of the ten idea cards, three of them approved. Plain HTML and CSS, no image."""
    return h.Figure(
        {"class": "hero-picture", "aria-hidden": "true"},
        h.Ul(
            {"class": "ideas"},
            [
                h.Li(
                    {"class": "idea approved" if approved else "idea"},
                    h.Span({"class": f"tag tag-{category.lower()}"}, category),
                    h.Span({"class": "idea-title"}, title),
                    h.Span({"class": "check"}, "✓" if approved else ""),
                )
                for category, title, approved in SAMPLE_IDEAS
            ],
        ),
    )


def code_block(lines: tuple[str, ...]) -> HtmlElement:
    def line(text: str) -> HtmlElement:
        command, sep, comment = text.partition("#")
        if not sep:
            return h.Code(text)
        if not command.strip():
            return h.Code(h.Span({"class": "c"}, "#" + comment))
        return h.Code(command, h.Span({"class": "c"}, "#" + comment))

    return h.Div(
        {"class": "code"},
        h.Button({"class": "copy", "type": "button", "aria-label": "Copy code block"}, "Copy"),
        h.Pre([line(text) for text in lines]),
    )


def step_view(anchor: str, number: str, label: str, title: str, paragraphs: tuple[str, ...]) -> HtmlElement:
    return h.Li(
        {"class": "step", "id": anchor},
        h.Div({"class": "step-num", "aria-hidden": "true"}, number),
        h.Div(
            {"class": "step-body"},
            h.P({"class": "step-label"}, label),
            h.H3(title),
            [h.P(text) for text in paragraphs],
        ),
    )


def arrow() -> HtmlElement:
    return svg.Svg(
        {"width": "14", "height": "14", "viewBox": "0 0 16 16", "aria-hidden": "true", "class": "arrow"},
        svg.Path({"d": "M3 8h10M9 4l4 4-4 4", "fill": "none", "stroke": "currentColor", "stroke-width": "1.6"}),
    )


def where_to_go(config: Config) -> HtmlElement:
    readme = config.repo_url + "#"
    items = [
        (config.repo_url, "Read the source", "Vite and React in front, a small Node API behind, and node:test suites."),
        (readme + "vercel", "Deploy on Vercel", "The same API runs as a Vercel function. Check it at /api/health."),
        (readme + "behaviour", "How it decides", "Windows, quotas, repeats, the last-run marker, and the drafting rules."),
        (readme + "caveats", "Caveats", "What was tested only against mocks, and why every draft needs a human read."),
    ]
    if config.app_url:
        items.insert(0, (config.app_url, "Open the app", "Save your two keys and run a search."))
    return h.Ul(
        {"class": "cards"},
        [h.Li(h.A({"href": href}, title, arrow()), h.P(text)) for href, title, text in items],
    )


def render(config: Config) -> HtmlElement:
    return page(
        "News Search AI: from the day's news to three posts",
        h.Main(
            {"id": "home"},
            h.Section(
                {"class": "hero"},
                h.Div(
                    {"class": "hero-text"},
                    h.H1("Find the news. Approve three. Get the posts."),
                    h.P(
                        {"class": "lead"},
                        "News Search AI is a small research desk. One agent reads the last day of "
                        "news, you choose three stories, and two agents write the posts.",
                    ),
                ),
                hero_picture(),
            ),
            h.Div(
                {"class": "prose"},
                h.P(
                    "It looks for Oracle, PeopleSoft and general tech news, proposes ten ideas with a "
                    "dated source each, and drafts a LinkedIn post and an X thread for every idea you "
                    "approve. Your keys stay on the server. You stay the editor.",
                ),
                h.H2("How it works"),
                h.Ol({"class": "steps"}, [step_view(*step) for step in STEPS]),
                h.H2({"id": "keys"}, "Your keys stay on the server"),
                h.Ul({"class": "facts"}, [h.Li(text) for text in KEY_FACTS]),
                h.H2({"id": "run"}, "Run it"),
                code_block(RUN_LINES),
                h.P(
                    {"class": "muted"},
                    "In ",
                    h.Code("dev:mock"),
                    " any keys work, so you can try the whole flow without spending a cent. "
                    "On Vercel the API runs as one function; sessions live in memory, so a "
                    "long-running Node host is the reliable choice.",
                ),
                h.H2("Where to go"),
                where_to_go(config),
                h.P(
                    {"class": "muted"},
                    "Drafts are model output. Check every claim against its sources before you post.",
                ),
            ),
        ),
        config.repo_url,
    )
