import os
from dataclasses import dataclass, fields
from typing import Any


@dataclass(frozen=True, slots=True)
class Config:
    """Every setting, each read from the env var of the same name in capitals."""

    # Where the source lives. The page links to it from the header and "Where to go".
    repo_url: str = "https://github.com/purush001/news-search-stario-ai"
    # Where the app itself runs, if it is deployed. Empty hides the "Open the app" link.
    app_url: str = ""

    @classmethod
    def from_env(cls) -> "Config":
        values: dict[str, Any] = {}
        for f in fields(cls):
            raw = os.environ.get(f.name.upper())
            if raw is not None:
                values[f.name] = type(f.default)(raw)
        return cls(**values)
