# Build log — Long Tail Survival Index

## 2026-12-11
- Plan dibaca. Form klaim API key sudah disubmit pengguna; key BELUM datang.
- Riset endpoint dari docs publik: megafilter `pool_age_min/max` (jam)
  memungkinkan kohort umur 1/7/14/30 hari. Detail: docs/endpoints.md.
  Bentuk respons BELUM TERVERIFIKASI live (tanpa key).
- Pipeline `scripts/fetch_survival.py`: mode live (env COINGECKO_API_KEY,
  pro-api, header x-cg-pro-api-key) + mode fixture sintetis berlabel.
  Alive = reserve>=$1000 & volume24>=$100. Output data/survival.json
  dengan provenance endpoint+params+timestamp+mode.
- Dashboard v1 `site/index.html` (static, tanpa dependensi, SVG inline):
  kartu kohort, kurva decay, tabel per launchpad/DEX, metodologi,
  provenance, atribusi CoinGecko. Mode fixture: banner DEMO DATA +
  headline disembunyikan (anti-fabrikasi).
- Tes: pipeline fixture jalan (4 kohort x400 pool sintetis); HTTP serve
  200; JS syntax OK; render smoke test DOM stub: semua section terisi,
  banner fixture tampil. Screenshot visual BELUM (tidak ada chromium di VM).
- README sesuai syarat submit (setup, .env.example, How CoinGecko API is
  used, How Solana is used, slot screenshot+demo URL TODO). Belum push GitHub.
- Blocker: API key CoinGecko dari email. Begitu datang: verifikasi bentuk
  respons live, sesuaikan parser bila perlu, fetch data riil, deploy Pages,
  screenshot, video demo <=3 menit, submit sebelum 16 Des 06:59 WIB.
