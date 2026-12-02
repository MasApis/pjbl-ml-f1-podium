> Kembali ke [indeks ticket](README.md).
> Pemilik: **Muhammad Al Fikri Akbar**. Aturan kepemilikan: `AGENTS.md` Bagian 3.

# T-02 — Unduh dataset dan tulis sumber data

| | |
|---|---|
| **Pemilik** | Muhammad Al Fikri Akbar |
| **Prasyarat** | T-01 selesai |
| **Estimasi** | 45–60 menit |

**Tujuan:** menyediakan data mentah yang sah dan terdokumentasi.

**Langkah:**
1. Unduh dataset "Formula 1 World Championship (1950–2020)" dari Kaggle. Bisa lewat
   `python scripts/download_data.py` (butuh Kaggle CLI) atau unduh manual lalu ekstrak.
2. Pastikan ada 6 CSV di `data/raw/`: `results.csv`, `races.csv`, `constructors.csv`,
   `circuits.csv`, `drivers.csv`, `qualifying.csv`.
3. Jalankan pemeriksaan: `python scripts/download_data.py --check`.
4. Isi `data/README_data.md`: nama dataset, tautan, lisensi (baca halaman Kaggle), tanggal
   akses, sumber asli (Ergast), cara memperoleh, dan catatan etika/UU PDP.

**Output:**
- `data/raw/*.csv` (tidak di-commit).
- `data/README_data.md` terisi lengkap.
- `progress/T-02_dataset.md`.

**DoD:**
- [ ] Enam CSV ada dan terbaca `pandas.read_csv(..., na_values=["\\N"])`.
- [ ] Lisensi dan tanggal akses tertulis, bukan dikira-kira.
- [ ] Catatan etika: data publik, tidak memakai atribut pribadi sebagai fitur.
- [ ] `python scripts/download_data.py --check` lulus (output disalin).

**File yang boleh diubah:** `data/README_data.md`, `data/raw/` (lokal), `scripts/download_data.py`.
