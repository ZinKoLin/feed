# Roadmap

## Phase 1 — Own JSON publisher (MVP) ✅ skeleton done

- [x] Folder/project structure (`C:\Projects\sklive-own-api`)
- [x] iptv-org + Sahara collector, m3u parser, normalizer (stdlib only)
- [x] `dist/*.json` publisher + fail-soft + index metadata
- [x] Offline tests (`tests/`, `tools/smoke_test.py`)
- [ ] `data/sources/` ကိုယ်ပိုင် curated playlist စုခြင်း (user လုပ်)
- [x] GitHub repo ထုတ် (`ZinKoLin/feed`, public) + Pages deploy
      (base: `https://zinkolin.github.io/feed/`, manual run `49476751323` ✓)
- [ ] Cron publish (`*/30`): scheduled runs at the 06:30 and 07:00 UTC
      boundaries were not observed within the check windows (07:02Z);
      manual `workflow_dispatch` verified twice (latest run `49484251831`,
      live index regenerated 07:01:35Z). Keep watching future boundaries.

## Phase 1.5 — App integration

- [x] Desktop: own URL primary + m3u fallback (`OWN_FEED_BASE`,
      `parse_own_feed`/`fetch_own_feed` in `desktop/src/main.rs`;
      `cargo test` 20/20 incl. `parses_own_feed_json_shape` — GUI
      screenshot verify ကျန်သေးသည်)
- [x] Android TV: plain-JSON loader (`appendOwnFeed`) before m3u fallback;
      verified on phone `f900a06b` (logcat `OwnFeed: iptv added=11520`,
      IPTV Playlist shows 11520 channels). TV 0.1.34 (35) APK on Desktop.
- [ ] Release tag/note တွင် own-feed အကြောင်း ဖော်ပြ (release လုပ်ချိန်မှ)

## Phase 2 — Fixture backend (Option B)

- [ ] Public sports API ရွေး + key (env var) + fixtures collector
      (match list, kickoff UTC→local conversion က app ဘက်မှာပဲ လုပ်)
- [ ] `data/channel_map.json` မှာ league keyword → channel mapping
- [ ] `match_feed=true` channel တွေ ထုတ်ခြင်း (stream URL က map ကနေ)

## Phase 3 — (စဉ်းစားဆဲ) ကိုယ်ပိုင် hosting

- ကိုယ်ပိုင်/လိုင်စင်ရ source ရမှသာ စဉ်းစားမယ်။
- လိုအပ်မည့်များ: ingest (FFmpeg), HLS packaging, CDN, monitoring.
- အခုအချိန်ထိ မလုပ်သေးဘူး — cost/DMCA risk ကြောင့်။

## မလုပ်သည်များ

- RB/AK47/SK Tech API ကို scrape လုပ်ပြီး mirror ထုတ်ခြင်း (dependency ကျန်နေ)
- Paid/licensed source မရှိဘဲ premium sport stream ဖြန့်ခြင်း
