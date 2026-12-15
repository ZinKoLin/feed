"""Offline smoke test: sample m3u -> parse -> normalize -> FeedResult shape."""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app.m3u import parse_m3u  # noqa: E402
from app.normalize import dedupe, feed_dict, to_channel  # noqa: E402

SAMPLE = """#EXTM3U
#EXTINF:-1 tvg-id="TestChannel.mm@SD" tvg-logo="https://example.com/logo.png" group-title="Myanmar",Test Channel MM
#EXTVLCOPT:http-user-agent=TestAgent/1.0
https://example.com/test/index.m3u8
#EXTINF:-1 tvg-id="SportsTwo.us" group-title="Sports",Sports Two
https://example.com/sports2/stream
#EXTINF:-1 tvg-id="TestChannel.mm@SD" group-title="Myanmar",Test Channel MM
https://example.com/test/index.m3u8
"""


def main() -> int:
    raws = parse_m3u(SAMPLE)
    assert len(raws) == 3, raws
    channels = dedupe([to_channel(r, "smoke") for r in raws])
    assert len(channels) == 2, channels  # duplicate url+name removed
    assert channels[0].country == "MM", channels[0]
    assert channels[0].headers.get("http-user-agent") == "TestAgent/1.0"
    assert channels[0].stream_type == "hls"
    payload = feed_dict(channels)
    assert set(payload) == {"channels", "countries"}
    for field in ("name", "url", "country", "headers", "live", "stream_type",
                  "license", "start_at", "source_name"):
        assert field in payload["channels"][0], field
    print("smoke_test OK:", len(channels), "channels, countries=",
          [c["code"] for c in payload["countries"]])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
