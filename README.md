# SK Live — ကိုယ်ပိုင် Feed API (sklive-own-api)

SK Live Desktop / Android TV app တွေ လက်ရှိ မှီနေတဲ့ upstream feed
(RB protobuf API, AK47 `events.txt`, SK Tech `events.txt`, `mm2d3d/lite`)
တွေကို **ကိုယ်ပိုင် source** တွေနဲ့ အစားထိုးဖို့ သက်သက် ခွဲထားတဲ့ project ပါ။

> အရေးကြီးချက်: RB/AK47 လို Premium match stream
> (server-side signed URL + ClearKey) ကို ဒီ project က **မထုတ်ပေးပါဘူး** —
> အဲဒါက broadcast rights လိုပါတယ်။ ဒီ project ရဲ့ ရည်ရွယ်ချက်က
> **public playlist နဲ့ ကိုယ်စုတဲ့ channel တွေကို ကိုယ်ပိုင် JSON feed အဖြစ်
> ထုတ်ပေးခြင်း** ဖြစ်ပြီး၊ app ဘက်က အဲဒီ JSON ကိုပဲ ဖတ်စေဖို့ ပါ။
> အသေးစိတ်: [docs/SOURCES.md](docs/SOURCES.md)၊ [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)

## ဘာလုပ်သလဲ (MVP)

1. Public IPTV playlist တွေ (`iptv-org` index/categories, Sahara Myanmar)
   နဲ့ `data/sources/` အောက်က ကိုယ်ပိုင် `.m3u` တွေကို fetch/parse လုပ်တယ်။
2. SK Live Desktop/TV က လက်ရှိ ဖတ်နေတဲ့ `FeedResult {channels, countries}`
   format အတိုင်း normalize လုပ်တယ် ([docs/API_FORMAT.md](docs/API_FORMAT.md))။
3. `dist/<feed>.json` တွေ + `dist/index.json` (generated_at, counts) ထုတ်တယ်။
4. `dist/` ကို static host (GitHub Pages / Cloudflare / VPS) ပေါ် တင်ရင်
   app က အဲဒီ URL ကိုပဲ ဖတ်ရုံပဲ။ Local test အတွက် `app/server.py` ပါပါတယ်။

Feed အမည်များ: `iptv` (All channels + Myanmar merge), `sports`, `movies`,
`music`, `news`, `myanmar` — Desktop/TV menu တွေနဲ့ တူညီစေရန်။

## Run

Dependencies မလိုပါ (Python 3.10+ stdlib only)।

```powershell
cd C:\Projects\sklive-own-api
python tools\build_feed.py              # dist/*.json ထုတ် (online fetch)
python -m app.server                    # http://127.0.0.1:8000/ ပေါ် serve
python tools\smoke_test.py              # parser/normalizer စစ် (offline)
python -m unittest discover tests -v    # unit tests
```

Config: `.env` မလိုပါ — environment variable တွေနဲ့ ပြင်နိုင်တယ်
([`.env.example`](.env.example) ကြည့်ပါ): `SKLIVE_FEED_OUT`, `SKLIVE_FEED_PORT`,
`SKLIVE_FEED_TIMEOUT`။

## Project structure

```
app/        config, m3u parser, collectors, normalize, publisher, server
tools/      build_feed.py (CLI), smoke_test.py
tests/      unittest (offline, sample m3u)
data/       sources/ (ကိုယ်ပိုင် .m3u ထည့်ရန်), channel_map.json (league->channel map skeleton)
docs/       API_FORMAT / ARCHITECTURE / SOURCES / ROADMAP
dist/       build output (gitignored) — .gitkeep သာ tracked
.github/    build-feed.yml — scheduled build + GitHub Pages deploy skeleton
```

## App ဘက်ချိတ်ဆက်ပုံ (နောက်ပိုင်း)

- Desktop: `desktop/src/main.rs` ရဲ့ feed constants ကို ဒီ server ရဲ့
  `dist/*.json` URL တွေသို့ ပြောင်းရန် (Upstream primary → Own primary swap)။
- Android TV: `SkFeed.java` / `Ak47Feed.java` envelope parser အစား
  ဒီ plain JSON ကို ဖတ်တဲ့ parser အသစ် (သေးငယ်တဲ့ ပြောင်းလဲမှု)।
- အသေးစိတ် roadmap: [docs/ROADMAP.md](docs/ROADMAP.md)

## Status

- [x] Folder + MVP collector/publisher (iptv-org + Sahara, stdlib only)
- [x] Offline unit tests + smoke test
- [x] GitHub repo `ZinKoLin/feed` (public) + Pages deploy —
      manual dispatch run `49476751323` အောင်မြင်၊ live စစ်:
      `https://zinkolin.github.io/feed/index.json` (HTTP 200)
- [ ] Scheduled cron (`*/30 * * * *`): 06:30 / 07:00 UTC boundaries နှစ်ခုစလုံး
      observation window ထဲ မပေါ်သေးဘူး — manual dispatch (`49484251831`)
      နဲ့ live feed refresh အလုပ်လုပ်ကြောင်း verify ပြီးသား
- [ ] `data/sources/` ကိုယ်ပိုင် curated playlist စုခြင်း
- [x] Desktop/TV မှာ own-feed primary ပြောင်း + verify
      (Desktop: cargo test 20/20 · TV: phone logcat `iptv added=11520`)
- [ ] Phase 2: public sports fixture API (TheSportsDB စသည်) ချိတ်ခြင်း
