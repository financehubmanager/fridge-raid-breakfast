# SIM-JUDGE REPORT — u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6

- Model proxy: deepseek/deepseek-v4.1-flash:free (deepseek; BUKAN juri asli z-ai/glm-5.3-flash — sinyal RELATIF, bukan prediksi rank)
- NEW: /tmp/sim-fridge/new
- OLD: /tmp/sim-fridge/old
- REF: REF-FriedRice-v1 — known result: Entry KITA SENDIRI (bukan entry orang lain): Fried Rice v1, R1 #505/1655 55,7%, lalu DQ gelombang 3 Des (bukan kalah juri). Referensi top-rank resep terdekat; HANYA dibaca untuk duel, TIDAK PERNAH disalin.
- REF: REF-BananaCake-v3 — known result: Entry KITA SENDIRI (bukan entry orang lain): Banana Cake v3, R2 #2186/2775 44,2%, lalu DQ gelombang 3 Des (bukan kalah juri). Referensi top-rank resep terdekat; HANYA dibaca untuk duel, TIDAK PERNAH disalin.
- Panggilan deepseek: 6 (max 8/run) | token total: 20669
- Panel win rate NEW: 0.83 (2.5/3 duel)

## Verdict: ITERASI LAGI

new does NOT beat old in the sim duel: do not spend submit quota on this revision; use the deciding criterion + reasons below as the next fix brief

## Duel

### NEW vs OLD

- call order NEW-first: winner NEW margin +1, deciding criterion #4; reason: The entries are nearly identical, but A is more cookable because it gives a quantity for the chilli flakes. That small precision edge decides the duel.
  - k1: tie — Both meet the quick high-protein student-fridge breakfast brief.
  - k2: tie — Flavor and texture are essentially the same; the smoke cue is minor.
  - k3: tie — Both are one-pan, quick, and followable; the smoke cue does not materially change practicality.
  - k4: A — A specifies a pinch of chilli flakes, while B leaves the amount unquantified.
  - k5: tie — The name is identical and equally catchy.
- call order OLD-first: winner OLD margin +1, deciding criterion #3; reason: A wins on practicality: the simpler oil cue is easier to follow before class, while B's later chilli-quantity fix is only a minor cookability improvement.
  - k1: tie — Both meet the quick high-protein student-fridge breakfast brief.
  - k2: tie — Same ingredients and seasoning; the oil cue is a minor technique difference, not a clear taste advantage.
  - k3: A — A's 'till it shimmers' is simpler and safer for a sleepy student than B's 'just starts to smoke'.
  - k4: B — B specifies 'a pinch' of chilli flakes, improving quantity clarity.
  - k5: tie — Same catchy, accurate title.
- **hasil duel: split (avg margin +0.0)**

### NEW vs REF-FriedRice-v1

- call order NEW-first: winner NEW margin +4, deciding criterion #1; reason: Criterion 1 is decisive: A is a quick high-protein breakfast from basic student-fridge ingredients, while B is a more elaborate fried rice that does not meet that brief.
  - k1: A — A is an 8-minute high-protein breakfast built from eggs, oats, frozen spinach, and yogurt; B is fried rice with prawns and salted egg, not a quick student-fridge breakfast.
  - k2: B — B has richer, more layered flavors and textures, though A is still plausible and savory.
  - k3: A — A uses one pan and basic staples with fewer steps; B needs a wok, day-old rice, prawns, and several specialty sauces.
  - k4: A — Both are cookable, but A gives a clear per-serving protein estimate while B does not.
  - k5: tie — Both names are catchy and accurately describe the dish.
- call order REF-FriedRice-v1-first: winner NEW margin +5, deciding criterion #1; reason: B wins criterion 1 decisively: it is a 10-minute high-protein breakfast from student staples, while A is a more elaborate fried rice that misses the brief.
  - k1: B — B is an 8-minute high-protein breakfast built from oats, eggs, yogurt and frozen spinach; A is a prawn salted-egg fried rice that does not fit the student-fridge breakfast brief.
  - k2: A — A reads more immediately delicious with salted egg, prawns, aromatics and lime; B is plausible but less craveable.
  - k3: B — B uses one pan and basic staples in 8 minutes; A needs a wok, day-old rice, prawns, salted egg and more prep.
  - k4: B — B gives a clear protein estimate and enough quantities; A is precise but omits protein per serving.
  - k5: A — A's name is catchy and accurately describes the dish; B's 'cake' is memorable but slightly oversells the oat-egg base.
- **hasil duel: NEW (avg margin +4.5)**

### NEW vs REF-BananaCake-v3

- call order NEW-first: winner NEW margin +5, deciding criterion #1; reason: A meets the core 10-minute high-protein student-fridge breakfast brief, while B is a long-bake cake and fails that first criterion.
  - k1: A — A is an 8-minute high-protein breakfast from student-fridge staples; B is a long-bake cake.
  - k2: B — B reads more immediately delicious, though A's savory flavor combo is plausible.
  - k3: A — A uses one pan and 8 minutes; B needs an oven and 60-70 minutes.
  - k4: A — A gives quantities, ordered steps, and a protein estimate; B omits protein per serving.
  - k5: A — A's name is catchy and accurately describes the oat-egg dish; B's one-pound title is less precise.
- call order REF-BananaCake-v3-first: winner NEW margin +5, deciding criterion #1; reason: Criterion 1 is decisive: B directly satisfies the 10-minute, high-protein, student-fridge breakfast brief, while A is a long-baked banana cake. B is therefore overwhelmingly better for this bounty.
  - k1: B — B is an 8-minute high-protein breakfast from eggs, oats, yogurt, and frozen spinach; A is a long-baked cake.
  - k2: A — A sounds richer and more craveable, though B's savory flavor combination is plausible.
  - k3: B — B uses one pan and 8 minutes, while A needs an oven, tin, and 60-70 minutes.
  - k4: B — B gives clear quantities, ordered steps, and a protein estimate; A is cookable but lacks protein per serving.
  - k5: B — B's name is catchy and closely matches the crackling oat-egg dish, while A's is clear but less distinctive.
- **hasil duel: NEW (avg margin +5.0)**

## Framing yang direplikasi (RULES.txt kit, dossier-view/v1)

- Contact sheet: cover di atas muat 768x480, sisanya sebaris di bawah di sel kecil (140px), tidak pernah diperbesar; satu JPEG per entry.
- Outline: outline.txt bila ada, else teks dossier.json dipotong ~3.500 karakter, else daftar file + deklarasi pertama.
- Duel: tanpa seri, margin 1-5, 2 panggilan (dua urutan), skor = rata-rata; kriteria pertama yang berbeda memutuskan kecuali kriteria berikut berbeda jauh lebih besar.

## Batasan jujur

- Model proxy (deepseek) seleranya BERBEDA dari juri asli (GLM-5.3-flash). Sim mengukur 'apakah revisi mengalahkan versi lama / referensi DI MATA MODEL INI', bukan rank asli.
- 4 anchor house tidak diketahui (screenshot/dossier mereka tidak tersedia), jadi tidak ada kalibrasi win rate absolut.
- Dinamika playoff/Swiss (Thankful: 3 game Swiss tidak cukup masuk playoff) tidak bisa disimulasikan dari duel.
- 1-2 duel per pasangan = sampel kecil; ulangi panel bila hasilnya split/imbang sebelum mengambil keputusan submit.
---

## Catatan sim-judge (tambahan manual, 3 Des 2026 ~22:50 WIB)

### Provider: Gemini GAGAL, verdict ini DeepSeek saja

- Panel Gemini (gemini-3.5-flash, provider default) GAGAL 2× dengan **HTTP 429** — pertama ~22:41 WIB, kedua ~23:00 WIB (retry sekali di dalam skrip sudah habis di tiap percobaan). Panel DeepSeek (`deepseek/deepseek-v4.1-flash:free` via Sandbase) yang di atas adalah satu-satunya panel yang selesai.
- Sesuai skill: **verdict DeepSeek = opini kedua / cadangan, BUKAN pengganti verdict Gemini** — kalibrasi DeepSeek tidak mentransfer 1:1 (kalibrasi awal 2/2 arah benar, pasangan jarak jauh). Bila Gemini pulih sebelum fixer selesai, ulangi panel dengan Gemini untuk verdict primer; bila keduanya berselisih, Gemini yang dipakai.
- Jumlah panggilan: Gemini 2 panggilan gagal (1 duel pertama, 2× 429); DeepSeek 6 panggilan, 20.669 token total, ~10 menit.

### CAVEAT — margin vs referensi TERINFLASI di k1 (sesuai brief §94)

- Fried Rice v1 dan Banana Cake v3 adalah resep **NON-sarapan** (nasi goreng / kue panggang 60–70 menit). Di bawah k1 §94 (sarapan 10 menit high-protein kulkas mahasiswa) keduanya kalah otomatis melawan entry sarapan mana pun — jadi margin **+4,5 (Fried Rice)** dan **+5,0 (Banana Cake)** terinflasi dan BUKAN bukti entry kita kuat secara absolut.
- Sinyal yang paling bermakna: **NEW vs OLD = split (margin rata-rata +0,0)** dan penilaian **k2–k5 vs referensi**:
  - **k2 (lezat): referensi MENANG di kedua urutan pada kedua duel** — Fried Rice (salted egg + prawns + aromatics + lime) dan Banana Cake sama-sama "reads more immediately delicious" dibanding oat-egg cake kita yang "plausible but less craveable". Ini kelemahan nyata entry kita, bukan artefak k1.
  - **k3 (praktis): NEW menang** atas kedua referensi (satu wajan, 8 menit, bahan dasar).
  - **k4 (bisa dimasak): NEW menang** atas kedua referensi (takaran lengkap + protein ~28g; kedua referensi tidak mencantumkan protein per porsi).
  - **k5 (nama): seri vs Banana Cake; vs Fried Rice 1–1** — panggilan kedua: nama Fried Rice dinilai lebih catchy dan "cake" kita "slightly oversells the oat-egg base".

### Mengapa NEW vs OLD split — brief fixer

- Dua perbaikan fixer **saling meniadakan** di mata DeepSeek: takaran chilli flakes ("a pinch") menang di **k4** (call 1: NEW +1, k4), tapi cue minyak baru **"just starts to smoke" kalah di k3** (call 2: OLD +1, k3) — dinilai kurang sederhana/aman untuk mahasiswa mengantuk dibanding "till it shimmers".
- **Brief fixer (1 putaran, lalu sim ulang sekali):** pertahankan takaran chilli flakes; kembalikan cue minyak yang aman/sederhana (mis. "till it shimmers") atau ganti cue asap dengan cue yang tidak menghukum k3 (mis. "till it shimmers and sizzles"). Opsional bila masih ada karakter: perkuat k2 (satu frasa rasa yang lebih craveable, tanpa menambah bahan di luar kulkas dasar) — k2 adalah satu-satunya kriteria di mana referensi mengalahkan kita di luar k1.
- **JANGAN ubah main.py di luar fixer ini; JANGAN submit sebelum sim ulang; JANGAN menyalin referensi.**

### Aturan verdict koordinator

- Verdict skrip: **ITERASI LAGI** (NEW tidak mengalahkan OLD — split, bukan kalah; panel win rate 0,83 dari 2 kemenangan vs referensi + 0,5 split).
- Sisa waktu ke R1 (4 Des 13:00 WIB): ~14 jam dari 22:50 WIB 3 Des.
- Bila setelah 1 putaran fixer + sim ulang SEKALI masih ITERASI LAGI, kembali ke **versi terbaik LAYAK SUBMIT menurut tester (v1.1)** — gerbang TIDAK BOLEH membunuh entry layak submit; skor ditulis jujur.
- Perbaikan kecil pada skrip: regex kriteria di `sim-judge.py` tidak mengenali header §94 ("Kriteria juri BERURUTAN") — ditambah pola itu (satu baris, aditif, tidak mengubah perilaku seksi lain). Tanpa perbaikan ini panel tidak bisa jalan untuk bounty ini.
