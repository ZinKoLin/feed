# Project change log

## 2026-12-15 — Cron observation + app releases shipped

- Scheduled runs did not appear at the 06:30 or 07:00 UTC boundaries
  (checked through 07:02Z); manual dispatch run `49484251831` succeeded
  and regenerated the live feed (`generated_at` 07:01:35Z, errors empty).
  Scheduling remains configured but unconfirmed — same symptom previously
  seen with the lite mirror sync schedule.
- Apps shipped `ZinKoLin/feed`-primary builds: Desktop 0.3.18 and TV 0.1.34
  GitHub releases published (m3u commits `68a1862`, `f5b5986`, docs
  `3a19638`); desktop GUI verified (IPTV Playlist 11,538 channels,
  `OWN FEED` row metadata).

## 2026-12-15 — Phase 1.5: apps consume own feed as primary

- Desktop (`ZinKoLin/m3u` commit `68a1862`): IPTV + Sports/Movies/Music/
  News/Myanmar/Discovery fetch `https://zinkolin.github.io/feed/<feed>.json`
  first (`parse_own_feed`), existing m3u sources remain the fallback.
  Verified by `cargo test` 20/20 (new `parses_own_feed_json_shape`).
- Android TV 0.1.34 (same commit): `appendOwnFeed` JSON loader ahead of the
  m3u path for built-in feeds; custom URLs untouched. Verified on phone:
  IPTV Playlist 11520 channels, logcat `OwnFeed: iptv added=11520`.
- Remaining: first scheduled cron run observation; desktop GUI screenshot
  pass; release tagging when requested.

## 2026-12-15 — Option A started: GitHub repo + Pages live

- Created public repo `ZinKoLin/feed` from this project and pushed `main`
  (renamed from the local default `master`). Enabled GitHub Pages with
  build_type=workflow (`https://zinkolin.github.io/feed/`).
- Manual workflow_dispatch run `49476751323` succeeded in ~14s; verified
  live: `index.json` + all 6 feed files HTTP 200, `generated_at` fresh,
  errors empty (iptv 11538, sports 531, movies 756, music 784, news 1080,
  myanmar 26). FeedResult shape spot-checked (`channels`/`countries`, all
  Desktop Channel fields present).
- Added `FEED_BASE_URL` constant in `app/config.py` for app integration.
- Scheduled cron (`*/30 * * * *`) is configured; first scheduled run still
  to be observed before claiming cron verified. App-side integration
  (Phase 1.5) is next.

## 2026-12-15 — Separate project scaffolded (own API)

- Created `C:\Projects\sklive-own-api` as a standalone project, split from
  `C:\Projects\footballive` (SK Live Desktop/TV). Goal: own feed backend so
  the apps no longer depend solely on RB/AK47/SK Tech/Hub upstream APIs.
- MVP skeleton (stdlib-only Python): `app/collectors.py` fetches public
  iptv-org index/categories + Sahara Myanmar + local `data/sources/*.m3u`;
  `app/m3u.py` parses; `app/normalize.py` emits the Desktop `Channel` /
  `FeedResult {channels, countries}` shape exactly (see `docs/API_FORMAT.md`);
  `app/publisher.py` writes `dist/<feed>.json` + `index.json`, fail-soft.
- Local server stub `app/server.py` (stdlib http.server over `dist/`).
- GitHub Actions workflow skeleton (`.github/workflows/build-feed.yml`):
  30-min cron build -> Pages. Not yet deployed (repo not created yet).
- Decision recorded in the feasibility check: RB-style server-side signed
  URLs / ClearKey cannot be reproduced without broadcast rights; this
  project covers public/own playlists now, fixtures (Phase 2) later.
  See `docs/SOURCES.md`, `docs/ROADMAP.md`.
