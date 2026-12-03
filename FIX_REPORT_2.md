# FIX REPORT 2 — Fridge Raid Breakfast: The $5 Student Recipe Contest (v1.2)

- **Bounty:** `u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6`
- **Entry:** "CRACKLING OAT-EGG CAKE"
- **Waktu fix:** 3 Des 2026 ~22:55 WIB
- **Dasar:** SIM_JUDGE_REPORT.md — verdict sim-judge (panel DeepSeek; Gemini 429 2×): ITERASI LAGI. Duel NEW vs OLD split (margin rata-rata +0,0): dua perbaikan v1.1 saling meniadakan.
- **Versi sebelumnya (v1.1):** 937 karakter, sha256 `c33661c6e2fcf5a22923089f289e816560bfd45c41c07e9e23c227303833bd9d`

## 1. Perubahan

### Poin 1 — kembalikan cue minyak ke "till it shimmers" (k3)
- **Sebelum:** `1. Heat oil in one pan on high till it shimmers and just starts to smoke, 1 min.`
- **Sesudah:** `1. Heat oil in one pan on high till it shimmers, 1 min.`
- **Alasan:** sim-judge menilai "just starts to smoke" kalah di k3 — kurang sederhana/aman untuk mahasiswa mengantuk dibanding "till it shimmers" (call 2: OLD +1, k3). Takaran chilli flakes "a pinch of chilli flakes" yang menang di k4 (call 1: NEW +1, k4) DIPERTAHANKAN — kedua perbaikan v1.1 tidak lagi saling meniadakan. Cara memasak dan waktu TIDAK berubah: api tetap high, durasi tetap 1 menit, tanda selesai tetap visual. Biaya −25 karakter.
- **Catatan:** judul tetap menyebut "smoking pan" (nama entry tidak diubah, sesuai brief). Ketidakselarasan kata judul vs langkah 1 ini sudah ada di v1.0 dan dinilai tester LAYAK SUBMIT; sim-judge menilai cue "shimmers" lebih aman/sederhana, jadi trade-off ini diterima.

### Poin 2 — perkuat k2 dengan satu frasa rasa: "salty-tangy" pada yogurt
- **Sebelum:** `Dollop cold yogurt over the cracks, ...`
- **Sesudah:** `Dollop cold, salty-tangy yogurt over the cracks, ...`
- **Alasan:** sim-judge menilai rasa kita "plausible but less craveable" vs kedua referensi — k2 adalah satu-satunya kriteria di mana referensi mengalahkan kita di luar k1 (yang terinflasi karena referensi bukan sarapan). Frasa ini jujur terhadap bahan yang sudah ada: yogurt Yunani memang tangy, dan garam sudah dipakai di resep (langkah 2). Dipilih di atas "buttery edges" (tidak ada mentega di bahan — tidak jujur) dan "smoky-salty" pada paprika (paprika asapnya sendiri tidak asin; garam adalah bahan terpisah). Biaya +13 karakter.
- **Tidak ditambahkan:** bahan baru, langkah baru, backstory, nama/protein ~28g/waktu 8 menit — semuanya utuh.

## 2. Verifikasi (main.py dijalankan 2× dari direktori repo)

| Pemeriksaan | Hasil |
|---|---|
| sha256 run 1 | `d4238dcb16100e847ec84f3ed8dfe5a817f1902f8424f42238ebd412a1e68e2f` |
| sha256 run 2 | `d4238dcb16100e847ec84f3ed8dfe5a817f1902f8424f42238ebd412a1e68e2f` |
| Byte-identik antar run | ✅ (`cmp` lolos) |
| Panjang | 925 karakter / 925 byte (gate 1–1000) ✅ |
| UTF-8 valid | ✅, murni ASCII |
| Mode file | 0644 ✅ |
| Perubahan total vs v1.1 | −12 karakter (937 → 925) |

## 3. Commit lokal
- Pesan: "Fridge Raid Breakfast v1.2: kembalikan shimmers + perkuat k2"
- File yang diubah: `main.py`, `FIX_REPORT_2.md` (baru). Tidak ada file lain yang disentuh.
- Tidak ada submit, tidak ada repo GitHub baru.
