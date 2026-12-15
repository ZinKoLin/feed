"""Source collectors: public remote playlists + local data/sources/*.m3u."""
from __future__ import annotations

import urllib.request
from pathlib import Path

from app.config import USER_AGENT
from app.m3u import RawChannel, parse_m3u
from app.models import Channel
from app.normalize import dedupe, to_channel


def fetch_text(url: str, timeout: int = 25) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read().decode("utf-8", errors="replace")


def fetch_playlist(url: str, source_label: str, timeout: int = 25) -> list[Channel]:
    raws = parse_m3u(fetch_text(url, timeout=timeout))
    return dedupe([to_channel(r, source_label) for r in raws])


def fetch_local_sources(sources_dir: Path) -> list[Channel]:
    """Own curated playlists dropped into data/sources/*.m3u (flat)."""
    out: list[Channel] = []
    if not sources_dir.is_dir():
        return out
    for path in sorted(sources_dir.rglob("*.m3u*")):
        text = path.read_text(encoding="utf-8", errors="replace")
        raws: list[RawChannel] = parse_m3u(text)
        out.extend(to_channel(r, f"LOCAL · {path.parent.name}") for r in raws)
    return dedupe(out)
