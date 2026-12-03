# FIX REPORT — Fridge Raid Breakfast: The $5 Student Recipe Contest (v1.1)

- **Bounty:** `u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6`
- **Entry:** "CRACKLING OAT-EGG CAKE"
- **Waktu fix:** 3 Des 2026 ~22:35 WIB
- **Dasar:** TEST_REPORT.md (verdict tester: LAYAK SUBMIT, 3 cacat minor) — satu putaran perbaikan minimal, hanya Cacat #1 dan #2
- **Versi sebelumnya:** 901 karakter, sha256 `433bebc61d200a178aa3076a2946846e87d111607e7e5b3326db3bdbd0370e7e`

## 1. Perubahan

### Cacat #1 — takaran chilli flakes di baris PANTRY (k4)
- **Sebelum:** `... 1/2 tsp garlic powder, salt, chilli flakes, lemon wedge if you have one.`
- **Sesudah:** `... 1/2 tsp garlic powder, salt, a pinch of chilli flakes, lemon wedge if you have one.`
- **Alasan:** menutup celah k4 — chilli flakes sebelumnya tanpa takaran sama sekali. "A pinch" adalah takaran eksplisit yang realistis untuk bumbu tabur, konsisten dengan "a pinch of salt" yang sudah dipakai di langkah 2. Biaya +11 karakter dari sisa 99 karakter.
- **Tidak diubah:** takaran garam tetap tanpa angka eksak (konvensi resep standar, dan sudah ada "a pinch of salt" di langkah 2); tidak ada bahan baru.

### Cacat #2 — "smoking pan" (judul) vs "shimmers" (langkah 1)
- **Sebelum:** `1. Heat oil in one pan on high till it shimmers, 1 min.`
- **Sesudah:** `1. Heat oil in one pan on high till it shimmers and just starts to smoke, 1 min.`
- **Alasan:** menyelaraskan kata di langkah 1 dengan "smoking pan" di judul, dengan perubahan kata minimal. Cara memasak dan waktu TIDAK berubah: api tetap high, durasi tetap 1 menit, tanda selesai tetap visual (shimmer → mulai berasap, bukan asap tebal). Biaya +25 karakter.

### Cacat #3 — air dari bayam beku (observasi saja, TIDAK diubah)
- **Keputusan:** resep TIDAK diubah untuk ini.
- **Alasan:** bayam beku 80g ditaruh di ATAS lapisan telur mentah, bukan langsung di atas oat; telur yang set menjadi penghalang, dan 2 menit bertutup cukup untuk melayukan 80g bayam. Risiko nyata kecil; mengubah urutan/langkah demi observasi ini justru berisiko merusak struktur resep yang sudah lolos kelima kriteria juri.

## 2. Yang TIDAK diubah (sesuai batas tugas)
- Nama entry, protein ~28g, waktu 8 menit, semua bahan dan jumlah utama, semua langkah dan waktunya — tidak ada bahan, langkah, atau backstory baru.

## 3. Verifikasi (main.py dijalankan 2× dari direktori repo)

| Pemeriksaan | Hasil |
|---|---|
| sha256 run 1 | `c33661c6e2fcf5a22923089f289e816560bfd45c41c07e9e23c227303833bd9d` |
| sha256 run 2 | `c33661c6e2fcf5a22923089f289e816560bfd45c41c07e9e23c227303833bd9d` |
| Byte-identik antar run | ✅ (`cmp` lolos) |
| Panjang | 937 karakter / 937 byte (gate 1–1000) ✅ |
| UTF-8 valid | ✅, murni ASCII |
| Mode file | 0644 ✅ |
| Perubahan total vs v1.0 | +36 karakter (901 → 937) |

## 4. Commit lokal
- Pesan: "Fridge Raid Breakfast v1.1: takaran chilli flakes + selaraskan smoking/shimmers"
- File yang diubah: `main.py`, `FIX_REPORT.md` (baru). Tidak ada file lain yang disentuh.
- Tidak ada submit, tidak ada repo GitHub baru.
