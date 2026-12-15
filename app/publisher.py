"""Build all feeds and write dist/*.json + dist/index.json.

Fail-soft: one source failing does not stop the others; failures are
recorded in index.json under "errors".
"""
from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

from app import config as cfg
from app.collectors import fetch_local_sources, fetch_playlist
from app.config import Config
from app.models import Channel
from app.normalize import dedupe, feed_dict


def _label(feed: str) -> str:
    return {
        "iptv": "IPTV Playlist",
        "sports": "Sports",
        "movies": "Movies",
        "music": "Music",
        "news": "News",
        "myanmar": "Myanmar",
    }.get(feed, feed)


def build_feeds(config: Config) -> tuple[dict[str, list[Channel]], dict[str, str]]:
    feeds: dict[str, list[Channel]] = {}
    errors: dict[str, str] = {}

    def safe(name: str, fn) -> list[Channel]:
        try:
            return fn()
        except Exception as exc:  # noqa: BLE001 - fail-soft by design
            errors[name] = str(exc)
            return []

    myanmar = safe(
        "myanmar",
        lambda: fetch_playlist(cfg.MYANMAR_URL, _label("myanmar"), config.timeout),
    )
    index = safe(
        "iptv-index",
        lambda: fetch_playlist(cfg.IPTV_INDEX_URL, _label("iptv"), config.timeout),
    )
    feeds["iptv"] = dedupe(index + myanmar + fetch_local_sources(config.sources_dir))
    feeds["myanmar"] = myanmar

    for name, url in cfg.IPTV_CATEGORIES.items():
        feeds[name] = safe(name, lambda u=url, n=name: fetch_playlist(u, _label(n), config.timeout))

    return feeds, errors


def publish(config: Config, feeds: dict[str, list[Channel]], errors: dict[str, str]) -> dict:
    out_dir: Path = config.out_dir
    out_dir.mkdir(parents=True, exist_ok=True)
    index: dict = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "feeds": {},
        "errors": errors,
    }
    for name, channels in feeds.items():
        payload = feed_dict(channels)
        (out_dir / f"{name}.json").write_text(
            json.dumps(payload, ensure_ascii=False), encoding="utf-8"
        )
        index["feeds"][name] = {"count": len(channels), "file": f"{name}.json"}
    (out_dir / "index.json").write_text(
        json.dumps(index, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    return index


def build_and_publish(config: Config) -> dict:
    feeds, errors = build_feeds(config)
    return publish(config, feeds, errors)
