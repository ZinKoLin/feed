# Output format — SK Live FeedResult

Published base URL: `https://zinkolin.github.io/feed/`
(`app/config.py:FEED_BASE_URL`) — e.g. `.../feed/iptv.json`, `.../feed/index.json`.

`dist/<feed>.json` ဖိုင်တိုင်းက Desktop `FeedResult` struct
(`footballive/desktop/src/main.rs:140-144`) နဲ့ တူညီတဲ့ shape ရှိနေရမယ်:

```json
{
  "channels": [ { "name": "...", "url": "...", "...": "..." } ],
  "countries": [ { "code": "MM", "name": "MM" } ]
}
```

## Channel fields (Desktop struct အတိုင်း)

| Field | Type | Own feed အဓိပ္ပာယ် |
|---|---|---|
| `name` | string | Channel အမည် (m3u EXTINF name) |
| `url` | string | Stream URL (direct m3u8/ts) |
| `country` | string | tvg-id suffix (MM, US...) |
| `region` | string | group-title |
| `meta` | string | `OWN FEED · <source label>` |
| `headers` | object | EXT VLCOPT headers (User-Agent, Referer) |
| `live` | bool | true |
| `stream_type` | string | `hls` / `dash` / `` |
| `license`, `license_headers` | string/object | ClearKey/widevine — own feed မှာ default ဗလာ |
| `premium`, `match_feed` | bool | false (Phase 2 fixture မှာ match_feed=true သုံးမယ်) |
| `home_team`, `away_team`, `*_logo_url`, `start_at`, `status`, `league`, `match_country`, `home_score`, `away_score` | — | Fixture feed အတွက် ကြိုထည့်ထားတဲ့ field များ (Phase 2) |

`index.json` — publish metadata:

```json
{
  "generated_at": "2026-12-15T00:00:00+00:00",
  "feeds": { "iptv": {"count": 11520, "file": "iptv.json"} },
  "errors": {}
}
```

## Feed files

| File | Source |
|---|---|
| `iptv.json` | iptv-org index + Sahara Myanmar + `data/sources/*.m3u` |
| `sports.json` / `movies.json` / `music.json` / `news.json` | iptv-org categories |
| `myanmar.json` | Sahara Myanmar |

App ဘက်မှာ ဒီ URL တွေကို primary၊ upstream (mm2d3d/lite mirror) ကို
fallback အဖြစ် သုံးရန် ရည်ရွယ်ထားတယ် (Roadmap Phase 1.5)။
