"""RawChannel -> SK Live Channel conversion + dedupe + country list."""
from __future__ import annotations

from app.m3u import RawChannel
from app.models import Channel, Country


def guess_stream_type(url: str) -> str:
    low = url.lower().split("?", 1)[0]
    if low.endswith(".m3u8"):
        return "hls"
    if low.endswith(".mpd"):
        return "dash"
    return ""


def country_from_tvg_id(tvg_id: str) -> str:
    """iptv-org ids look like 'ChannelName.mm@SD' / 'Foo.us' -> country code."""
    head = tvg_id.split("@", 1)[0]
    if "." in head:
        return head.rsplit(".", 1)[-1].upper()
    return ""


def to_channel(raw: RawChannel, source_label: str) -> Channel:
    return Channel(
        name=raw.name,
        url=raw.url,
        country=country_from_tvg_id(raw.tvg_id),
        region=raw.group,
        meta=f"OWN FEED · {source_label}",
        headers=dict(raw.headers),
        live=True,
        stream_type=guess_stream_type(raw.url),
        source_name=source_label,
    )


def dedupe(channels: list[Channel]) -> list[Channel]:
    seen: set[tuple[str, str]] = set()
    out: list[Channel] = []
    for ch in channels:
        if not ch.url:
            continue
        key = (ch.name.lower(), ch.url)
        if key in seen:
            continue
        seen.add(key)
        out.append(ch)
    return out


def countries_of(channels: list[Channel]) -> list[Country]:
    codes = sorted({c.country for c in channels if c.country})
    return [Country(code=code, name=code) for code in codes]


def feed_dict(channels: list[Channel]) -> dict:
    """FeedResult shape: {channels: [...], countries: [...]}"""
    return {
        "channels": [c.to_dict() for c in channels],
        "countries": [c.to_dict() for c in countries_of(channels)],
    }
