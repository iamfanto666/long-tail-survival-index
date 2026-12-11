# Superteam Long Tail — Plan (riset 2026-12-11)

Sumber: halaman hackathon + listing AI Agents/Analytics/Consumer/Trading (superteam.fun, dibaca 11 Des 2026), form Tally klaim API key, Builder Kit KIT.md. Listing Seeker Mobile Apps belum terindeks publik saat riset — detailnya BELUM TERVERIFIKASI selain: track ke-5, native Android, hadiah termasuk Seeker phones (8 phone total di pool), cash per track konsisten $6.250 (total $31.250/5).

## Fakta inti
- Build window 1–15 Des 2026; submission tutup 15 Des 23:59 UTC = 16 Des 06:59 WIB. Hasil 22 Des.
- Pool: $31.250 USDC + API plans $90.432 + 8 Seeker phones, 5 track, 25 pemenang (5/track).
- Cash tiap track sama: #1 $3.000, #2 $2.000, #3 $1.250 USDC (+ Lite plan 1 thn); #4–5 hanya Analyst plan 1 thn, TANPA cash.
- Syarat submit (semua track sama): link live app/demo (tanpa UI → link repo), repo GitHub publik, video demo ≤3 menit (YouTube/Loom/X, bisa dibuka siapa pun), README (setup, .env.example tanpa key asli, bagian "How Coingecko API is used", "How Solana is used", 2–4 screenshot/GIF), atribusi data Coingecko.
- Eligibility: individu/tim worldwide; proyek dibangun selama hackathon (fitur baru sejak 1 Des bila proyek lama, dijelaskan di README); satu proyek satu track; data Coingecko API harus inti; wajib pakai Solana (data onchain Solana / connect wallet / sign tx / bayar / program); API key jangan pernah di-commit — key bocor / hasil fabrikasi = diskualifikasi; reskin Builder Kit recipe = tidak dinilai.
- Judging (semua track): usefulness, Coingecko data at work, execution (judge bisa jalanin dari README), Solana integration, design+demo 3 menit. Lens per track: AI Agents=otonom+grounded; Analytics=insight orisinal+akurat+shareable; Consumer=orang awam bisa pakai tanpa bantuan; Trading=angka benar+risko terlihat; Seeker=native Android (belum terverifikasi detail).
- Field teramati riset sebelumnya (11 Des): AI Agents ±450 submission, Analytics ±363. Consumer/Trading/Seeker: BELUM TERVERIFIKASI.
- Klaim API key Analyst gratis: form Tally https://tally.so/r/4arjxO sebelum 12 Des 23:59 UTC (13 Des 06:59 WIB). Field: email (key dikirim ke sini), nama, X handle (opsional), link profil Superteam Earn (wajib, buat matching), GitHub (opsional), negara domisili (wajib, eligibility). Analyst s/d 31 Des: 500k calls, 500 RPM, REST+WebSocket, tanpa webhook, endpoint eksklusif (megafilter). Key untuk proyek sendiri, jangan dibagi/dipublish.
- Profil/wallet: form klaim butuh link profil Earn; apakah wallet wajib sebelum submit tidak dinyatakan di listing (BELUM TERVERIFIKASI) — USDC dibayar Superteam via Earn ke wallet profil, jadi tautkan sebelum submit. KYC: sponsor Coingecko (bukan Superteam), umumnya tanpa KYC; belum terverifikasi untuk listing ini.

## Rekomendasi track: Analytics, Data & Media
Alasan: cash sama di semua track, jadi penentu = peluang top-3. AI Agents field terbesar (±450) dan paling generik (chatbot token). Seeker butuh native Android + dApp Store dalam 4 hari = risiko eksekusi tertinggi. Trading menuntut akurasi finansial yang diverifikasi ketat. Consumer menuntut UX awam + demo mulus. Analytics: static site + caching resmi boleh, lens-nya insight orisinal — cocok dengan kekuatan kita (studi data terukur, coverage-verification, angka bersitasi), dan produknya bisa selesai + didemo dalam 4 hari.

## Konsep: "Long Tail Survival Index" — berapa lama token Solana bertahan hidup?
Dashboard + laporan otomatis yang mengukur survival token Solana long-tail: dari pool yang dibuat N hari lalu, berapa % masih punya likuiditas/volume riil hari ini, dipecah per launchpad/kategori, dengan kurva decay 1/7/14/30 hari.
- Data: megafilter (pool creation time, likuiditas, volume), pool OHLCV, Token Info/security, kategori. Semua angka di halaman menampilkan timestamp + endpoint sumber (grounded, anti-fabrikasi).
- Pembeda dari dashboard generik: (1) metodologi survival/survivorship-bias eksplisit — token mati tetap dihitung, bukan cuma yang masih hidup; (2) dataset + script reproduksi di repo (judge bisa re-run, execution point); (3) insight headline yang shareable ("X% token launchpad Y mati dalam 7 hari") + kartu share; (4) auto weekly note dari data yang sama.
- Solana integration: data onchain Solana murni (pool/token Solana), opsional connect wallet untuk cek token sendiri masuk kohort mana.
- Demo 3 menit: masalah → angka headline → drill-down launchpad → reproduksi dari README.

## Pembagian kerja
Pengguna sendiri:
1. HARI INI: isi form klaim API key (tally.so/r/4arjxO) — email, nama, link profil Superteam Earn, negara Indonesia. X/GitHub opsional.
2. Lengkapi profil Superteam Earn (nama, bio singkat, link GitHub/X bila mau) + tautkan wallet Solana penerima USDC sebelum submit.
3. Teruskan email API key yang datang ke Wowok lewat jalur aman (jangan paste key di chat publik; Secure Vault) — key tidak pernah masuk repo.
4. Approve video demo + teks submission final, lalu klik Submit sendiri di listing Analytics sebelum 16 Des 06:59 WIB (target submit 15 Des malam WIB).
5. Opsional: posting build-in-public di X tag @coingecko_api @superteam (perlu izin per posting).

Wowok:
1. Build dashboard + pipeline data + script reproduksi, repo publik di GitHub @iamfanto666.
2. README lengkap sesuai syarat, screenshot/GIF, atribusi Coingecko.
3. Script + produksi video demo ≤3 menit, teks submission.
4. Deploy live demo (Pages), cek judge bisa jalanin dari README.

## Risiko jujur
Top-3 dari ±363+ submission analytics; hadiah cash hanya top-3. Tanpa API key Analyst (klaim telat), megafilter/endpoint eksklusif tidak tersedia → konsep melemah. Key datang via email, waktu kirim tidak dijamin — klaim hari ini juga.
