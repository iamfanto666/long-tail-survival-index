# CoinGecko endpoint research (2026-12-11, VERIFIED LIVE)

Sumber: docs.coingecko.com/docs/defi-onchain-analytics (updated 2026-11-23),
coingecko.com/learn/megafilter-endpoint, coingecko.com/learn/how-to-track-new-tokens-onchain.

## Megafilter (inti proyek)
- `GET https://pro-api.coingecko.com/api/v3/onchain/pools/megafilter`
- Premium: Analyst tier ke atas. Auth header `x-cg-pro-api-key`.
- Param umur yang BENAR (terverifikasi live 2026-12-11):
  `pool_created_hour_min`/`pool_created_hour_max` (jam). Nama
  `pool_age_min/max` dari docs ringkas DIABAIKAN diam-diam oleh API
  (respons tetap 200 tanpa filter) — jebakan nyata, ketahuan karena
  `pool_created_at` sampel tidak masuk jendela.
- `sort=pool_created_at_desc` valid dan dipakai agar sampel kronologis,
  bukan bias trending (default `h6_trending`).
- Bentuk respons terverifikasi live: JSON:API-ish `data[]` (20/page) dengan
  `attributes` (name, address, reserve_in_usd string, volume_usd{h24,...}
  string, pool_created_at) + `relationships.dex.data.id`, dan `included[]`
  (dex/token). Parser cocok tanpa perubahan.
- Kedalaman indeks terukur 2026-12-11 (halaman per jendela 48 jam):
  ~3d >4.999, ~5d 4.313, ~7d 2.886, ~9d 272, ~14d 92, ~30d 97.
  Indeks menyimpan semua pool ±8 hari terakhir, lalu membuang yang tidak
  aktif — denominator kohort tua = pool yang masih terindeks.

## Endpoint pendukung (cadangan)
- `/onchain/networks/{network}/new_pools` — pool 48 jam terakhir.
- `/onchain/networks/solana/trending_pools`, `/onchain/search/pools`.
- `/onchain/networks/{network}/pools/{address}/ohlcv/{timeframe}`.
- `/onchain/networks` — daftar network id.

## Rate limit
- Analyst (dari plan hackathon): 500k calls, 500 RPM s/d 31 Des 2026.
- Pipeline: sleep 0.25 dtk antar-page, maks 20 page/kohort (di-disclose bila kena cap).
