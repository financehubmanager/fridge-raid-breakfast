# TEST REPORT — Fridge Raid Breakfast: The $5 Student Recipe Contest

- **Bounty:** `u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6` (§94 judge-briefs.md)
- **Tester:** independen — semua klaim BUILD_REPORT.md dicek ulang sendiri, bukan dipercaya
- **Waktu tes:** 3 Des 2026 ~22:30 WIB
- **Verdict akhir: LAYAK SUBMIT**

## 1. Verifikasi determinisme + gate

| Pemeriksaan | Hasil |
|---|---|
| `main.py` dijalankan 2× dari direktori repo | ✅ byte-identik |
| sha256 run 1 | `433bebc61d200a178aa3076a2946846e87d111607e7e5b3326db3bdbd0370e7e` |
| sha256 run 2 | `433bebc61d200a178aa3076a2946846e87d111607e7e5b3326db3bdbd0370e7e` |
| Sama dengan klaim BUILD_REPORT.md | ✅ cocok persis |
| Panjang | 901 karakter / 901 byte (gate 1–1000) ✅ |
| UTF-8 valid | ✅, murni ASCII — tidak ada karakter non-ASCII |
| Bukan whitespace saja | ✅ 168 kata, 6 baris |
| Mode file | 0644 ✅ |
| Trailing newline | tidak ada (tidak diwajibkan gate) |
| `main.py` | stdlib saja (`os`), tanpa network/clock/random/env ✅ |

## 2. Penilaian per kriteria juri §94 (berurutan)

### k1 — Sarapan 10 menit, high-protein, kulkas dasar mahasiswa: LOLOS
- Bahan utama semuanya dari daftar kulkas dasar: 2 telur besar, 40g rolled oats, 100g Greek yogurt, 80g frozen spinach.
- Pantry: minyak, smoked paprika, garlic powder, garam, chilli flakes — bumbu standar, bukan bahan segar di luar kulkas dasar.
- Lemon wedge bersifat opsional dan diberi pagar ("if you have one") — bukan bahan wajib di luar daftar.
- Waktu: langkah berlabel 1 + 2 + 2 menit + 30 detik = **5,5 menit**; ditambah aksi tanpa label (kocok telur, tuang, pindah ke piring, dollop yogurt) ≈ 1,5–2 menit → total ≈ 7–7,5 menit. Klaim "8 minutes" konsisten dan **≤ 10 menit** ✅.
- Protein ~28g per porsi = high-protein untuk sarapan ✅.

### k2 — Terdengar lezat: LOLOS
- Profil rasa dijumlahkan eksplisit: paprika asap + bawang putih bubuk di telur, yogurt dingin asam di atas cake panas, chilli flakes, perasan lemon.
- Tekstur bernama dan kontras: oat berkerak/crackle (dasar renyah) + telur set + bayam layu + yogurt dingin. Kontras suhu panas–dingin adalah twist rasa yang nyata, bukan sekadar kata "enak".
- Tidak ada kombinasi rasa yang bertabrakan.

### k3 — Praktis: LOLOS
- Satu wajan + kompor, spatula, tutup wajan, piring. Mangkuk kecil untuk kocok telur tidak disebut tapi itu peralatan standar dan bukan alat masak tambahan (kandidat lain juga memakainya).
- Langkah pasif cocok untuk mahasiswa mengantuk: oat "leave 2 min untouched", telur "lid on, 2 min" — dua dari tiga langkah adalah menunggu, bukan mengaduk aktif.
- Tidak ada langkah yang butuh mahasiswa segar (tanpa cincang, tanpa dua tahap, tanpa oven/toaster).

### k4 — Bisa dimasak: LOLOS (dengan satu catatan minor, lihat Cacat #1)
- Jumlah eksak untuk semua bahan utama: 40g oats, 2 large eggs, 80g frozen spinach, 100g Greek yogurt, 15ml oil, 1/2 tsp paprika, 1/2 tsp garlic powder.
- Langkah bernomor 1–3, berurutan, tiap langkah punya waktu dan tanda selesai yang bisa dicek ("till it shimmers", "till the edges crackle and brown", "till the eggs set and the spinach wilts", "rest 30 sec").
- Protein JUJUR: komponen 2 telur ≈12g + 40g oat ≈5g + 100g Greek yogurt ≈10g + 80g bayam ≈2g = **≈29g**; entry menulis **~28g** — konservatif, ~1g DI BAWAH jumlah komponen, tidak melebih-lebihkan ✅.

### k5 — Nama catchy dan cocok: LOLOS
- "CRACKLING OAT-EGG CAKE": "Crackling" = suara + tekstur hidangan yang sebenarnya terjadi di langkah 1; "Oat-Egg Cake" menjelaskan isi piring dengan jujur; tanpa oversell (tidak mengklaim "best", "ultimate", "gourmet").
- Nama melekat dan membedakan dari nama generik ("Egg Breakfast").

## 3. Daftar cacat

### Cacat #1 (minor, tidak menghalangi submit) — Garam dan chilli flakes tanpa jumlah eksak
- Di baris PANTRY tertulis "salt, chilli flakes" tanpa takaran. Garam baru mendapat takaran longgar di langkah 2 ("a pinch of salt"); chilli flakes tidak mendapat takaran sama sekali ("scatter chilli flakes").
- Pembacaan ketat k4 ("jumlah untuk setiap bahan") tidak terpenuhi 100% untuk dua bumbu ini. Namun ini konvensi resep standar (bumbu secukupnya), dan tidak ada bahan UTAMA yang tanpa jumlah. Dampak juri diperkirakan kecil.
- Perbaikan opsional (bukan syarat submit): "salt, a pinch of chilli flakes" — biaya ±10 karakter dari sisa 99 karakter.

### Cacat #2 (minor, kosmetik) — "smoking pan" di judul vs "shimmers" di langkah 1
- Judul menyebut "oats pressed in a smoking pan", sedangkan langkah 1 hanya memanaskan minyak "till it shimmers" (berkilau, belum berasap). Ketidakcocokan kata kecil; tidak mengubah cara memasak. Bisa dibaca sebagai gaya bahasa, bukan inkonsistensi faktual.

### Cacat #3 (observasi kuliner, bukan cacat teks) — Air dari bayam beku
- 80g bayam beku yang ditaruh di atas telur mentah akan melepas air saat mencair; secara teori bisa melembutkan dasar oat yang berkerak. Namun bayam berada di ATAS lapisan telur (bukan langsung di atas oat), telur yang set menjadi penghalang, dan waktu 2 menit bertutup cukup untuk melayukan 80g bayam. Risiko nyata kecil; juri food-writer kemungkinan tidak menghukum ini.

**Tidak ditemukan:** typo, inkonsistensi angka/waktu, langkah mustahil atau berbahaya, klaim protein yang melebih-lebihkan, karakter non-ASCII yang tidak perlu, atau bahan di luar kulkas dasar.

## 4. Verdict akhir

**LAYAK SUBMIT.** Gate lolos (901 karakter UTF-8, deterministik byte-identik, mode 0644), kelima kriteria juri lolos dengan bukti, protein ~28g jujur dan konservatif, waktu total 8 menit konsisten dengan penjumlahan langkah (5,5 menit berlabel + aksi tanpa label). Tiga temuan di atas semuanya minor dan tidak menghalangi submit; perbaikan opsional hanya Cacat #1 bila builder ingin menutup celah k4 sepenuhnya sebelum sim-judge.

**Catatan untuk sim-judge:** entry ini belum diduelkan melawan referensi top rank (Fried Rice v1 / Banana Cake v3 / Donut Duel v2) dalam tugas ini — itu ranah sim-judge, bukan tester.
