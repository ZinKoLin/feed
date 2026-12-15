# Source policy — ဘာတွေ သုံးမယ် / မသုံးဘူး

## သုံးနိုင်သည်များ (ဒီ project ရဲ့ source)

- **Public data**: iptv-org database (public domain data + publicly
  available streams) — app တွေ လက်ရှိ IPTV menu မှာ သုံးနေတဲ့ အရင်းမြစ်။
- **Public playlists**: Sahara Myanmar extra playlist ကဲ့သို့သော
  public repo များ။
- **ကိုယ်တိုင် စုထားသော list**: `data/sources/` အောက်မှာ ထည့်သော
  public FTA / ကိုယ်ပိုင် လိုင်စင်ရ channel URL များ။
- **Fixture data (Phase 2)**: public/free sports API (TheSportsDB free
  tier စသည်) — schedule/score/logo သီးသန့်၊ stream မပါ။

## မသုံးသည်များ (ရည်ရွယ်ချက်ရှိရှိ ဖယ်ထားခြင်း)

- RB / AK47 / SK Tech upstream API ကို **တိုက်ရိုက် scrape/copy မလုပ်ဘူး**။
  သူတို့ server-side signed URL + ClearKey ကို ကိုယ်တိုင် mint/ဖြန့်တာ
  မလုပ်ဘူး — အဲဒါက broadcast rights လိုပြီး၊ upstream ကိုပဲ dependency
  ပြန်ဖြစ်စေလို့ "ကိုယ်ပိုင် API" ရည်ရွယ်ချက်နဲ့ မကိုက်ညီဘူး။
- ကိုယ်ပိုင် hosting မလုပ်သေးဘူး (ပထမအဆင့်) — stream ကို proxy/host လုပ်ရင်
  bandwidth + DMCA exposure ကြီးလာမယ်။ Direct public URL သာ သုံးတယ်။

## သတိပြုရန်

- GitHub Pages ပေါ် တင်ရင် JSON (channel URL များ) က **public** ဖြစ်မယ်။
  Private URL ပါတဲ့ curated list ကို `data/sources/*.m3u` မှာ ထားပြီး
  gitignore လုပ်ထားတယ် — publish မတိုင်ခင် စစ်ပါ။
- iptv-org stream တစ်ချို့က geo-block / token rotate ဖြစ်တတ်တယ် —
  publisher က source မ‌သေစေဖို့ fail-soft လုပ်ထားတယ်၊ count တွေ
  အပြောင်းအလဲရှိတာ ပုံမှန်ပဲ။
