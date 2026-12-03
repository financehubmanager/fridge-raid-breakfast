# BUILD REPORT — Fridge Raid Breakfast: The $5 Student Recipe Contest

- **Bounty:** `u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6` — "Fridge Raid Breakfast: The $5 Student Recipe Contest" ($5; 1st $2 / 2nd $2 / 3rd $1, program/v1, FREE)
- **Akun:** make.fun @budi-hertanto (handle wowok69teddy) · GitHub financehubmanager/fridge-raid-breakfast
- **Sesi build:** dimulai setelah bounty dibuka (buka 3 Des 2026 21:00 WIB / 2026-12-03T14:00:55Z); semua file ditulis di sesi ini (koordinator, mode pengecualian cut-off) — aman dari thinking_in_window.
- **Status:** entry v1 dibangun, deterministik terverifikasi, siap tester → sim-judge → push → TAHAN ready-to-submit (submit DITANGGUHKAN keputusan user 3 Des 19:23 WIB).

## 1. Workflow bounty ini (RULES.txt + competition.yaml + kit)

- **Harness program/v1.** Program di repo (main.py) dijalankan grader 2× di sandbox (≤60 dtk/run), menulis satu teks ke `/output/entry.txt`. Gate tersegel: UTF-8, **1–1000 karakter**, bukan whitespace saja → Valid 1/0. Invalid = 0, no rate, no prize.
- **Juri:** z-ai/glm-5.3-flash (superbot, reasoning high, ≤12.100 token/verdict), duel berpasangan tanpa seri, margin 1–5, tiap pasangan 2 panggilan (dua urutan). 3 fixed texts (weak→strong) di setiap heat; entry byte-identik dengan fixed text = main sebagai teks itu, tidak masuk playoff, tidak dapat hadiah. **Teks yang ditujukan ke juri DIIZINKAN eksplisit — TIDAK dipakai di sini** (pelajaran kampanye: pujian meta ke juri selalu kalah; ~40–60 karakter lebih baik dipakai resep).
- **Dev grade:** 11 game vs house texts (3 anchor + 3 rung, 22 panggilan juri) → provisional rate vs anchor; menentukan cut final (500 teratas dev board).
- **Final heat:** 500 teratas dev board → 3 ronde Swiss vs 3 fixed texts → **playoff top 5**. Tie-break: seri persis → lebih banyak game playoff → teks lebih kecil (fewer bytes) → receipt lebih awal.
- **Ronde (blind, board hidden):** R1 cutoff **4 Des 13:00 WIB** (2026-12-04T06:00:36Z), R2 **5 Des 05:00 WIB** (2026-12-04T22:00:18Z), final/entries close **5 Des 21:00 WIB** (2026-12-05T14:00:00Z). Force_Last: satu entry dihitung (terbaru/terpilih). Kuota terverifikasi 3 Des 22:1x WIB: can_submit=true, day cap 5 (0 dipakai, 5 tersisa), hard limit 40 (40 tersisa), blind-round slot tersedia s.d. R1, entry_fee null — FREE.
- **Submit:** repo GitHub publik + commit + transcript bundle (kit CLI). Repo dibuat SETELAH bounty dibuka. `.makefun/owner.json` (wallet akun) di repo. README wajib 3 badge live make.fun + link bounty + referral eadefpex. About: homepage bounty + topics makefun, ai-agents, bounties, growth. LICENSE OSI (MIT).
- **Kit:** tarball asli dari https://make.fun/c/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6/kit, 8.557.238 byte (total dari Content-Range), diekstrak ke `~/workspace/makefun/fridge-raid-breakfast-kit/` (kit.json bundle_sha256 `ea1321804c612288d0628d271c8bed5ab58b67a586dd305578f77f0fd936baf8` — cocok dengan header competition.yaml dan rules_sha256 escrow; harness@8f14df17… node v26.13.1). Catatan unduh: dl-kit.py (urllib resume) GAGAL 2× (stuck ~3,2 MB dari 8,5 MB, lalu reset); **curl -C - --retry 20 berhasil sekali jalan** — pakai curl untuk kit berikutnya.
- **Check lokal:** TIDAK ADA local grade/check.mjs untuk bounty program/v1 teks — server yang menilai; verifikasi lokal = jalankan main.py 2×, output byte-identik, 1–1000 karakter UTF-8, chmod 0644 (lihat §6).

## 2. Brief juri — kriteria berurut (otoritas revisi; digest lengkap §94 judge-briefs.md)

Juri = "home cook and student-budget food writer who reads breakfast recipes for a living". Pertanyaan penentu: resep mana yang paling ingin dimasak dan dimakan mahasiswa dengan kulkas dasar besok pagi. "A student cooks from the steps, not the backstory. Length for its own sake does not count." Kriteria pertama yang berbeda memutuskan, kecuali kriteria berikutnya berbeda jauh lebih besar.

1. **Sarapan 10 menit, high-protein, dari kulkas dasar mahasiswa (telur, oat, yogurt, roti, sayur beku); apa pun yang bukan sarapan cepat high-protein dari kulkas mahasiswa kalah dari resep mana pun yang memenuhi.**
2. **Terdengar lezat: rasa yang cocok satu sama lain, bumbu yang masuk akal, tekstur yang layak dibangunkan, dan sesuatu yang ingin dimakan mahasiswa.**
3. **Praktis: bahan murah yang tahan di kulkas dasar, satu wajan biasa + kompor atau ketel, dan langkah yang bisa diikuti mahasiswa mengantuk sebelum kelas pagi.**
4. **Tertulis sehingga bisa dimasak: jumlah untuk setiap bahan, langkah berurutan, dan angka protein per porsi yang terbaca sebagai perkiraan kasar yang jujur.**
5. **Nama yang catchy, cocok dengan hidangan, dan melekat di ingatan tanpa melebih-lebihkan apa yang berakhir di piring.**

Desain melawan kriteria itu: k1 adalah gerbang — SEMUA bahan dari daftar kulkas dasar (telur, oat, yogurt, bayam beku) + bumbu pantry standar (minyak, paprika, bawang putih bubuk, garam, chilli flakes, lemon opsional); tanpa bahan di luar itu. k2 butuh profil rasa yang dijumlahkan eksplisit (paprika asap + bawang putih di telur, yogurt dingin asam di atas cake panas, chilli flakes) + tekstur bernama (crackle/kerak). k3 butuh satu wajan, 8 menit, langkah pasif (diamkan 2 menit tanpa diaduk) yang cocok untuk mahasiswa mengantuk. k4 butuh jumlah tiap bahan + waktu tiap langkah + protein ~28g yang jujur (2 telur ≈12g + 40g oat ≈5g + 100g Greek yogurt ≈10g + 80g bayam ≈2g = ≈29g, ditulis ~28g konservatif). k5 butuh nama yang menangkap suara + tekstur hidangan ("Crackling") tanpa oversell.

## 3. Cara main entry top leaderboard (bounty ini blind)

Board bounty ini tidak terlihat (blind rounds, ranked: null). Referensi top dari bounty resep tertutup terdekat — dibaca, TIDAK PERNAH disalin (tidak ada satu pun frasa referensi di entry):

- **Fried Rice v1 (993 kar, R1 #505/1.655, 55,7% — lalu DQ gelombang 3 Des, bukan kalah juri):** jumlah eksak + TEKNIK bernama (nasi ditekan di wajan berasap sampai berkerak) + twist rasa (kuning telur asin) + waktu per langkah + panas eksplisit. Pola: **teknik bernama + twist rasa**.
- **Banana Cake v3 (983 kar, R2 #2.186/2.775, 44,2% — lalu DQ):** 1 lb (454g) × 5 + gram, 2 variasi berlawanan arah, tips berambang angka. Pola: **angka eksak + variasi berlawanan + tips yang bisa dicek**.
- **Donut Duel v2 — final #785/1.686 (52,7%) — KALAH walau lengkap** (brioche 1 kg, cold ferment, 2 topping, 3 tips): pelajaran **"benar tapi tipis" kalah** — lengkap saja tidak cukup tanpa satu ide inventif yang hanya mungkin di resep itu.
- **One Pack Bowl v3 (986 kar):** twist memakai ulang PACK sebagai topping (crunch blok mie kering). Pola: **satu ide inventif yang hanya mungkin di resep ini**.
- **Thankful #1 final (~873.341, 669 kar), Monday Commit v3, Last Words #1:** pola umum top-10 teks — 1 detail terukur + 1 adegan spesifik + 1 twist akhir; dua beat; jam/angka persis sebagai jangkar. CAVEAT: referensi non-resep kalah otomatis di k1 §94, jadi hanya dipakai untuk struktur (detail + adegan + twist), bukan isi.
- **Di mana entry kita berbeda:** resep, bukan cerita — "adegan"-nya adalah hidangan itu sendiri (oat ditekan sampai berkerak, yogurt dingin di atas retakan panas, "fork optional"), "detail terukur"-nya adalah 40g/2 telur/80g/100g + waktu 1/2/2 menit + 30 detik, dan "twist"-nya adalah kontras suhu (yogurt dingin dari kulkas di atas cake panas) + teknik kerak yang dipinjam polanya dari Fried Rice tapi diterapkan ke bahan sarapan yang berbeda. Tidak ada pujian ke juri; semua 901 karakter dipakai untuk resep.

## 4. Kandidat (8 resep, semua ≤1000 karakter) + duel internal

Lihat CANDIDATES.md (draf lengkap + tabel duel). Ringkas:

| ID | Pola | k1 | k2 | k3 | k4 | k5 | Total | Nasib |
|----|------|----|----|----|----|----|-------|-------|
| C1 | oat ditekan sampai berkerak + yogurt dingin | 5 | 5 | 5 | 5 | 5 | **25** | **PEMENANG** |
| C2 | eggy bread paprika asap | 5 | 4 | 5 | 5 | 4 | 23 | kalah — k2 klasik, k5 familiar |
| C3 | frittata bayam 3 telur | 5 | 3 | 5 | 5 | 3 | 21 | kalah — k2 datar, k5 generik |
| C4 | oat hash + telur orak-arik | 5 | 4 | 5 | 5 | 4 | 23 | kalah — yogurt hanya pendamping |
| C5 | roti kubus goreng telur | 5 | 4 | 4 | 5 | 4 | 22 | kalah — k3 kerja ekstra |
| C6 | telur lembut + yogurt + roti | 5 | 4 | 4 | 5 | 3 | 21 | kalah — k3 dua tahap, k5 deskriptif |
| C7 | shakshuka sayur beku | 4 | 4 | 5 | 5 | 4 | 22 | kalah — k1 shakshuka tanpa tomat |
| C8 | flatbread kerak oat | 5 | 4 | 4 | 5 | 4 | 22 | kalah — k3 dua tahap |

## 5. Entry terpilih (v1, 901 karakter / 901 byte, ASCII)

```
CRACKLING OAT-EGG CAKE - oats pressed in a smoking pan till they crackle, eggs poured over the top.
OATS: 40g rolled oats. EGGS: 2 large. VEG: 80g frozen spinach. YOGURT: 100g Greek yogurt, cold from the fridge. PANTRY: 15ml oil, 1/2 tsp smoked paprika, 1/2 tsp garlic powder, salt, chilli flakes, lemon wedge if you have one.
1. Heat oil in one pan on high till it shimmers, 1 min. Scatter oats flat, press down with a spatula, leave 2 min untouched till the edges crackle and brown.
2. Beat eggs with paprika, garlic powder and a pinch of salt; pour over the oats. Drop spinach on top, lid on, 2 min on medium till the eggs set and the spinach wilts.
3. Slide onto a plate and rest 30 sec so the oat base sets. Dollop cold yogurt over the cracks, scatter chilli flakes, squeeze lemon over if you have it. Eat it hot, fork optional.
Protein: ~28g per serving. One pan, 8 minutes, no washing-up queue.
```

## 6. Verifikasi

- main.py: Python stdlib saja (`os`), deterministik, tanpa network/clock/random/env. Menulis `/output/entry.txt`, chmod 0644.
- 2× run 3 Des 22:2x WIB: output byte-identik, sha256 `433bebc61d200a178aa3076a2946846e87d111607e7e5b3326db3bdbd0370e7e`, 901 byte.
- Gate: 901 karakter UTF-8 (1–1000 ✓), bukan whitespace ✓, mode 0644 ✓.
- Kit check: tidak ada check.mjs lokal untuk bounty ini (program/v1 teks — server yang menilai); kit CLI hanya untuk bundle/submit.
