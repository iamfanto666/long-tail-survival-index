# Superteam Earn submission — Long Tail Survival Index

Track: **Analytics, Data & Media** (Long Tail hackathon, CoinGecko × Superteam)
Listing: https://superteam.fun/earn/listing/long-tail-analytics-data-and-media-with-coingecko-data/
Deadline: **15 Dec 2026, 23:59 UTC = 16 Dec 2026, 06:59 WIB** · Results 22 Dec 2026

Listing "What to submit" (verified from the listing page, 11 Dec 2026): live
app/demo link, public GitHub repo, demo video ≤3 min (YouTube, Loom or X,
viewable by anyone with the link), README with setup + .env.example +
"How Coingecko API is used" + "How Solana is used" + 2–4 screenshots,
CoinGecko attribution. Form fields reported for the hackathon: project name,
public GitHub repo, demo video, role of the CoinGecko API, how Solana is
used, team X names.

Copy-paste each block below into the matching field.

---

## Field: Project name / Title

```
Long Tail Survival Index — 99.3% of last week's Solana launches are already dead
```

## Field: Description / What did you build?

```
Most token dashboards only show survivors. Trending lists and leaderboards hide every token that already died, so launchpad mortality is invisible — and every launch looks safer than it is.

The Long Tail Survival Index measures survival properly. Using the CoinGecko API's onchain megafilter on Solana, it samples 1,000 liquidity pools created ~1, ~7, ~14 and ~30 days ago (stratified across each age window, sorted chronologically, not by trending) and asks what share is still alive today. Alive means reserve ≥ $1,000 AND 24h volume ≥ $100. Dead pools stay in the denominator. That is the whole point.

Measured live on 11 Dec 2026: survival is 21.2% at ~1 day (212/1,000) and collapses to 0.7% at ~7 days (7/1,000) — 99.3% of last week's Solana launches are already dead. Pump.fun pools fall from 21.4% alive at ~1 day to 0.4% at ~7 days.

Honest limitation, published on the dashboard itself: the CoinGecko/GeckoTerminal index drops inactive pools after ~8 days (indexed pools per 48h window fall from ~57,700 at ~7d to ~1,800 at ~14d), so the 14d (8.3%) and 30d (10.6%) figures are survival among pools still indexed and overstate true survival. The clean read is the 1d → 7d decay.

Everything is reproducible: open dataset with full provenance (endpoint, params, timestamp, sampled pages), one dependency-free Python pipeline, and a static dashboard. Anyone with a CoinGecko API key can re-run it and re-measure.

Live demo: https://iamfanto666.github.io/long-tail-survival-index/
Repo: https://github.com/iamfanto666/long-tail-survival-index

Data by CoinGecko API. Not financial advice.
```

## Field: Live app / demo link

```
https://iamfanto666.github.io/long-tail-survival-index/
```

## Field: Public GitHub repo

```
https://github.com/iamfanto666/long-tail-survival-index
```

## Field: Demo video link (≤3 min, YouTube / Loom / X)

```
<PASTE YOUTUBE-UNLISTED OR LOOM LINK HERE — see checklist step 1>
```

Backup copy of the video file (same file you upload):
https://iamfanto666.github.io/long-tail-survival-index/long-tail-survival-index-demo.mp4

## Field: How is the CoinGecko API used? / Role of the CoinGecko API

```
CoinGecko API data is the core of the product — there is no other data source.

Endpoint: GET https://pro-api.coingecko.com/api/v3/onchain/pools/megafilter (Analyst plan), header x-cg-pro-api-key.

Cohorts are built with networks=solana plus pool_created_hour_min / pool_created_hour_max windows centred on 1/7/14/30 days, include=dex,base_token, sort=pool_created_at_desc (chronological, so the sample is not biased toward trending pools), paginated with page. Each cohort is a stratified sample of 50 pages spread evenly across the full age window (1,000 pools/cohort) after probing the cohort's total page depth.

We also verified live that the similarly named pool_age_min/max parameters are silently ignored, and documented that in the repo (docs/endpoints.md). Every generated dataset carries provenance: endpoint, params, timestamp, sampled pages and total cohort depth, so every number on the dashboard can be traced and reproduced.
```

## Field: How is Solana used?

```
The dataset is Solana-native: every pool and token measured is a Solana onchain liquidity pool (Pump.fun, PumpSwap, Raydium, Meteora, Orca, …) as indexed by CoinGecko's onchain API. The index answers a Solana-specific question — launchpad token mortality — that only exists because Solana's launchpad ecosystem creates tokens at this scale (~57,700 pools in a single 48-hour window at ~7 days old).
```

## Field: Team / X handles

```
@iamfanto
```

---

## Checklist submit buat Bos Fanto (urut, ±10 menit)

1. **Upload video dulu** (syarat listing: video harus di YouTube, Loom, atau X,
   bisa dibuka siapa pun yang punya link). File videonya:
   `long-tail-survival-index-demo.mp4` — download dari
   https://iamfanto666.github.io/long-tail-survival-index/long-tail-survival-index-demo.mp4
   lalu upload ke YouTube sebagai **Unlisted** (atau Loom). Judul:
   `Long Tail Survival Index — 99.3% of last week's Solana launches are already dead`.
   Salin link-nya.
2. Buka listing Analytics:
   https://superteam.fun/earn/listing/long-tail-analytics-data-and-media-with-coingecko-data/
   Login pakai akun Superteam-mu (@iamfanto), klik **Submit** / **Submit Now**.
3. Isi field satu per satu dari blok copy-paste di atas, urutan:
   Project name → Description → Demo link → GitHub repo → **Video link
   (tempel link YouTube/Loom dari langkah 1)** → How CoinGecko API is used →
   How Solana is used → X handle `@iamfanto`.
4. Cek sekali lagi: demo link kebuka, repo publik, video bisa diputar tanpa
   login. Jangan tempel API key di field mana pun.
5. Klik **Submit** sebelum **16 Des 06:59 WIB** (target kita 15 Des malam).
   Screenshot halaman konfirmasi, kirim ke Wowok buat dicatat.
6. Opsional, hanya kalau kamu mau: posting build-in-public di X tag
   @coingecko_api dan @superteam — teksnya Wowok siapkan, posting tetap
   izinmu per posting.
