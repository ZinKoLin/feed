"""Channel / FeedResult models.

Field names match Desktop's `Channel` struct in
footballive/desktop/src/main.rs exactly (serde field names), so the apps
can consume this output without a format adapter. RB/CM/AK47 internal
id fields (rb_match_id, ak47_links, ...) are intentionally omitted —
an own feed has no upstream ids to resolve.
"""
from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class Channel:
    name: str = ""
    url: str = ""
    country: str = ""
    region: str = ""
    meta: str = ""
    headers: dict = field(default_factory=dict)
    live: bool = True
    stream_type: str = ""
    license: str = ""
    license_headers: dict = field(default_factory=dict)
    premium: bool = False
    match_feed: bool = False
    home_team: str = ""
    away_team: str = ""
    home_team_logo_url: str = ""
    away_team_logo_url: str = ""
    start_at: int = 0
    source_name: str = ""
    status: str = ""
    league: str = ""
    match_country: str = ""
    home_score: object = None
    away_score: object = None

    def to_dict(self) -> dict:
        return {
            "name": self.name,
            "url": self.url,
            "country": self.country,
            "region": self.region,
            "meta": self.meta,
            "headers": self.headers,
            "live": self.live,
            "stream_type": self.stream_type,
            "license": self.license,
            "license_headers": self.license_headers,
            "premium": self.premium,
            "match_feed": self.match_feed,
            "home_team": self.home_team,
            "away_team": self.away_team,
            "home_team_logo_url": self.home_team_logo_url,
            "away_team_logo_url": self.away_team_logo_url,
            "start_at": self.start_at,
            "source_name": self.source_name,
            "status": self.status,
            "league": self.league,
            "match_country": self.match_country,
            "home_score": self.home_score,
            "away_score": self.away_score,
        }


@dataclass
class Country:
    code: str = ""
    name: str = ""

    def to_dict(self) -> dict:
        return {"code": self.code, "name": self.name}
