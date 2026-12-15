"""Minimal #EXTM3U parser (stdlib only).

Handles the shape used by iptv-org / Sahara playlists:
#EXTINF:-1 tvg-id=".." tvg-logo=".." group-title="..",Channel Name
#EXTVLCOPT:http-user-agent=...        (optional header lines)
https://...stream.m3u8
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field

_ATTR_RE = re.compile(r'(\w[\w-]*)\s*=\s*"([^"]*)"')
_VLLOPT_RE = re.compile(r"^#EXTVLCOPT:([^=]+)=(.*)$")


@dataclass
class RawChannel:
    name: str = ""
    url: str = ""
    tvg_id: str = ""
    tvg_logo: str = ""
    group: str = ""
    headers: dict = field(default_factory=dict)


def parse_m3u(text: str) -> list[RawChannel]:
    channels: list[RawChannel] = []
    pending: RawChannel | None = None
    for raw_line in text.splitlines():
        line = raw_line.strip()
        if not line:
            continue
        if line.startswith("#EXTINF"):
            attrs = dict(_ATTR_RE.findall(line))
            name = line.split(",", 1)[1].strip() if "," in line else ""
            pending = RawChannel(
                name=name,
                tvg_id=attrs.get("tvg-id", ""),
                tvg_logo=attrs.get("tvg-logo", ""),
                group=attrs.get("group-title", ""),
            )
            continue
        if line.startswith("#EXTVLCOPT") and pending is not None:
            m = _VLLOPT_RE.match(line)
            if m:
                pending.headers[m.group(1).strip()] = m.group(2).strip()
            continue
        if line.startswith("#"):
            continue
        # stream URL line
        if pending is not None:
            pending.url = line
            if pending.name and pending.url:
                channels.append(pending)
            pending = None
    return channels
