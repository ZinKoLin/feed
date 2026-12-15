# data/sources/ — ကိုယ်ပိုင် curated playlists

ဒီ folder အောက်မှာ ကိုယ်ပိုင် စုထားတဲ့ `.m3u` / `.m3u8` ဖိုင်တွေ ထည့်ရင်
builder က အလိုအလျောက် ဖတ်ပြီး `iptv` feed ထဲ merge လုပ်ပေးမယ်။

- Subfolder ခွဲလို့ရတယ် (ဥပမာ `sports/`, `myanmar/`) — folder အမည်က
  `meta` မှာ `LOCAL · <folder>` အဖြစ် ပြမယ်။
- `.m3u` ဖိုင်တွေကို `.gitignore` မှာ ချန်ထားတယ် (private URL ပါနိုင်လို့)။
  Public အဖြစ် publish လုပ်ချင်တဲ့ list ဆိုရင်မှ gitignore ကို ဖြုတ်ပါ။
- Source မူဝါဒ: [docs/SOURCES.md](../../docs/SOURCES.md) ကြည့်ပါ —
  public FTA / ကိုယ်ပိုင်လိုင်စင်ရ source သာ ထည့်ပါ။
