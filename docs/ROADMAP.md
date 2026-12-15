# Roadmap

## Phase 1 — Own JSON publisher (MVP) ✅ skeleton done

- [x] Folder/project structure (`C:\Projects\sklive-own-api`)
- [x] iptv-org + Sahara collector, m3u parser, normalizer (stdlib only)
- [x] `dist/*.json` publisher + fail-soft + index metadata
- [x] Offline tests (`tests/`, `tools/smoke_test.py`)
- [ ] `data/sources/` ကိုယ်ပိုင် curated playlist စုခြင်း (user လုပ်)
- [x] GitHub repo ထုတ် (`ZinKoLin/feed`, public) + Pages deploy
      (base: `https://zinkolin.github.io/feed/`, manual run `49476751323` ✓)
- [ ] Cron publish (`*/30`) scheduled run ပထမဆုံးကို စောင့် verify

## Phase 1.5 — App integration

- [ ] Desktop: own URL primary + upstream mirror fallback, verify screenshots
- [ ] Android TV: plain-JSON parser (Sk/Ak47 envelope အစား), verify emulator
- [ ] Contact/version bump + release notes တွင် own-feed အကြောင်း ဖော်ပြ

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
