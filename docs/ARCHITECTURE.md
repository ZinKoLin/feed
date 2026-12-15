# Architecture

## Pipeline

```
[public sources]                [this project]                [SK Live apps]
iptv-org index/categories  ─┐
Sahara Myanmar             ─┼─ collectors.fetch ─► m3u parse
data/sources/*.m3u (own)   ─┘        │
                                     ▼
                          normalize (Channel shape, dedupe)
                                     ▼
                          publisher ─► dist/*.json + index.json
                                     ▼
                          static host (Pages/Worker/VPS)
                                     ▼
                     Desktop constants / TV parser (own primary)
```

## တည်ဆောက်ပုံ ရွေးချယ်စရာများ (ကုန်ကျစရိတ် အစဉ်လိုက်)

1. **GitHub Pages + Actions cron ($0)** — အကြံပြုထား။
   `.github/workflows/build-feed.yml` က 30 မိနတ် cron နဲ့ build လုပ်ပြီး
   Pages ကို deploy မယ်။ Repo Settings → Pages → Source = GitHub Actions
   လုပ်ရုံပဲ။ App က raw Pages URL ကို ဖတ်မယ်။
   ကန့်သတ်ချက်: schedule နှောင့်နှေးတတ်တယ်၊ private repo မှာ Pages မရဘူး
   (public repo လိုမယ် — stream URL တွေ public ဖြစ်မယ် ဆိုတာ သတိပြုပါ)။
2. **Cloudflare Worker cron + KV/R2 ($0–5/လ)** — Worker က fetch+normalize
   လုပ်ပြီး R2/KV မှာ JSON တင်မယ်။ Schedule တိကျတယ်၊ cache header ကိုလည်း
   ထိန်းနိုင်တယ်။ Python ကို JS/port လုပ်ရတဲ့ အလုပ်တော့ ပိုတယ်။
3. **VPS cron + nginx ($5–10/လ)** — ဒီ Python code ကိုပဲ `cron` နဲ့ run၊
   `app/server.py` (သို့မဟုတ် nginx) နဲ့ `dist/` ကို serve လုပ်မယ်။
   Domain + HTTPS (Let's Encrypt) ပါရင် app update မလိုဘဲ host ပြောင်းလို့ရတယ်။

## Fail-soft & host rotation

- Source တစ်ခုသေရင် ကျန်တဲ့ feed တွေ ဆက်ထုတ်မယ် (`index.json:errors` မှာ မှတ်)။
- Publisher output က plain static JSON ဖြစ်လို့ host သေရင်
  app ဘက် host-resolver (cached → baked → resolve) ကို
  ကိုယ့် URL တွေအတွက်လည်း သုံးနိုင်တယ် — Desktop/TV နှစ်ဖက်လုံးမှာ
  အဲဒီ pattern ရှိနေပြီးသား (AK47/SK Tech/RB အတွက်)။

## App integration points (Phase 1.5)

- Desktop: `desktop/src/main.rs` `LIVE_UPSTREAM/LIVE_MIRROR` constants
  နေရာမှာ own URL ကို primary ထားရန်; IPTV menu တွေ (`read_feed`) က
  per-feed JSON ကို ဖတ်ရန် ပြောင်းရန်။
- Android TV: `Ak47Feed.java`/`SkFeed.java` envelope decrypt အစား
  plain `FeedResult` JSON parser အသစ်; `HostResolver.java` က own host
  candidate အတွက်လည်း reuse လုပ်နိုင်မယ်။
