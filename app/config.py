"""Feed source configuration.

Only public / own sources belong here: iptv-org public database and
the Sahara Myanmar extra playlist (same public sources the apps already
use for their IPTV menus), plus local files under data/sources/.
See docs/SOURCES.md for the source policy.
"""
from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

USER_AGENT = "SKLiveOwnFeed/0.1 (+https://github.com/ZinKoLin)"

# Public base URL of the published feed (GitHub Pages, workflow deploy).
# Apps should fetch "<base><feed>.json" / "<base>index.json" from here.
FEED_BASE_URL = "https://zinkolin.github.io/feed/"

IPTV_INDEX_URL = "https://iptv-org.github.io/iptv/index.m3u"
IPTV_CATEGORIES = {
    "sports": "https://iptv-org.github.io/iptv/categories/sports.m3u",
    "movies": "https://iptv-org.github.io/iptv/categories/movies.m3u",
    "music": "https://iptv-org.github.io/iptv/categories/music.m3u",
    "news": "https://iptv-org.github.io/iptv/categories/news.m3u",
}
MYANMAR_URL = (
    "https://raw.githubusercontent.com/botahtaungonlinestore/"
    "Sahara-IPTV-Data/main/extra_myanmar.m3u"
)

ROOT = Path(__file__).resolve().parent.parent


@dataclass(frozen=True)
class Config:
    out_dir: Path = ROOT / "dist"
    sources_dir: Path = ROOT / "data" / "sources"
    timeout: int = 25

    @classmethod
    def from_env(cls) -> "Config":
        return cls(
            out_dir=Path(os.environ.get("SKLIVE_FEED_OUT", ROOT / "dist")),
            sources_dir=ROOT / "data" / "sources",
            timeout=int(os.environ.get("SKLIVE_FEED_TIMEOUT", "25")),
        )
