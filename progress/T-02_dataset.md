# T-02 — Unduh dataset dan tulis sumber data

| | |
|---|---|
| Pemilik | Azizul Rizki Mahadi |
| Agent/model | Copilot SDK in VS Code (model tidak ditampilkan di sesi) |
| Tanggal mulai | 2026-12-02 21:43 |
| Tanggal selesai | 2026-12-02 21:51 |
| Commit | dicatat setelah commit |
| Status | `dikerjakan` |

## Tujuan

Mengunduh snapshot Kaggle yang berakhir pada 2020, memvalidasi enam CSV yang diperlukan,
dan mendokumentasikan sumber, lisensi, cara memperoleh, serta catatan etikanya.

## Prasyarat dan input

- Ticket prasyarat: T-01 — `selesai` di `README.md`.
- File/data yang dibaca: `AGENTS.md`, `README.md`, ticket T-02, `data/README_data.md`,
  `scripts/download_data.py`, `progress/TEMPLATE.md`.
- Identitas yang diwakili: Azizul Rizki Mahadi.

## Langkah yang benar-benar dijalankan

1. Memastikan `data/raw/` hanya berisi `.gitkeep` sebelum unduh dan mengecek status Git.
2. Memeriksa metadata halaman/API Kaggle: lisensi CC0: Public Domain, sumber yang
   diakui Ergast, serta dataset terbaru di halaman yang sudah mencakup 2024.
3. Memeriksa daftar berkas Kaggle version 10 dan menetapkan snapshot tersebut setelah
   pengguna memilih rentang yang berhenti pada 2020.
4. Memasang KaggleHub di lingkungan Python lokal dengan `python -m pip install kagglehub`;
   `requirements.txt` tidak diubah.
5. Percobaan unduh langsung ke `data/raw/` gagal karena folder berisi `.gitkeep` dan
   KaggleHub menolak output directory yang tidak kosong. Tidak ada berkas yang ditimpa.
6. Mengunduh handle `rohanrao/formula-1-world-championship-1950-2020/versions/10`
   ke temporary directory, memeriksa rentang tahun dari `races.csv`, lalu menyalin hanya
   enam CSV yang diwajibkan ke `data/raw/`. Temporary directory dibersihkan otomatis.
7. Menjalankan `python scripts/download_data.py --check` dan membaca penuh semua enam CSV
   dengan `pandas.read_csv(..., na_values=["\\N"])`.
8. Mengisi `data/README_data.md` dan membuat dokumen progres ini.

## Output

| Path | Isi | Status |
|---|---|---|
| `data/raw/results.csv` | hasil balapan; lokal, diabaikan Git | dibuat |
| `data/raw/races.csv` | jadwal dan tahun balapan; lokal, diabaikan Git | dibuat |
| `data/raw/constructors.csv` | data konstruktor; lokal, diabaikan Git | dibuat |
| `data/raw/circuits.csv` | data sirkuit; lokal, diabaikan Git | dibuat |
| `data/raw/drivers.csv` | identitas pembalap; lokal, diabaikan Git | dibuat |
| `data/raw/qualifying.csv` | hasil kualifikasi; lokal, diabaikan Git | dibuat |
| `data/README_data.md` | sumber, versi, lisensi, tanggal akses, cara unduh, etika | diperbarui |
| `progress/T-02_dataset.md` | catatan pelaksanaan dan verifikasi T-02 | dibuat |

## Angka/hasil penting

| Metrik | Nilai | Sumber |
|---|---|---|
| Snapshot Kaggle | version 10 | handle versi yang diunduh |
| Rentang tahun | 1950–2020 | pembacaan penuh kolom `year` pada `races.csv` |
| Lisensi | CC0: Public Domain | metadata halaman/API Kaggle |
| Berkas diwajibkan dan terbaca | 6 dari 6 | output `--check` dan full-read |
| Baris `results.csv` | 24.960 | full-read lokal |
| Baris `races.csv` | 1.035 | full-read lokal |
| Baris `constructors.csv` | 211 | full-read lokal |
| Baris `circuits.csv` | 76 | full-read lokal |
| Baris `drivers.csv` | 850 | full-read lokal |
| Baris `qualifying.csv` | 8.694 | full-read lokal |

## Keputusan yang ditanyakan ke manusia

| Pertanyaan | Jawaban | Tanggal |
|---|---|---|
| Gunakan versi terbaru (hingga 2024), versi historis hingga 2020, atau tunda? | Pilih versi yang berhenti pada 2020; hasil pemeriksaan lokal version 10 menunjukkan rentang 1950–2020 | 2026-12-02 |

## Verifikasi

Perintah:

```powershell
python scripts/download_data.py --check
```

Hasil asli:

```text
results.csv          kolom=18  contoh_baris=5
races.csv            kolom= 8  contoh_baris=5
constructors.csv     kolom= 5  contoh_baris=5
circuits.csv         kolom= 9  contoh_baris=5
drivers.csv          kolom= 9  contoh_baris=5
qualifying.csv       kolom= 9  contoh_baris=5

OK: semua CSV ada dan terbaca dengan na_values=['\\N'].
```

Pemeriksaan tambahan membaca penuh berkas dengan `pandas.read_csv(..., na_values=["\\N"])`:

```text
FULL_READ results.csv: rows=24960, columns=18
FULL_READ races.csv: rows=1035, columns=8
FULL_READ constructors.csv: rows=211, columns=5
FULL_READ circuits.csv: rows=76, columns=9
FULL_READ drivers.csv: rows=850, columns=9
FULL_READ qualifying.csv: rows=8694, columns=9
YEAR_RANGE races.csv: 1950-2020
```

`git check-ignore -v data/raw/results.csv` mengonfirmasi berkas mentah diabaikan:

```text
.gitignore:9:data/raw/*    data/raw/results.csv
```

## Kendala dan solusi

- Unduhan langsung ke `data/raw/` menghasilkan `FileExistsError: output_dir is not empty`
  karena `.gitkeep` sudah ada. Folder tidak dipaksa ditimpa; dataset diunduh ke temporary
  directory, lalu enam CSV yang diperlukan disalin ke `data/raw/`.
- Dataset terbaru Kaggle saat diakses mencakup sampai 2024. Snapshot version 10 dipakai
  dan rentang tahun aktual diverifikasi 1950–2020, sesuai keputusan pengguna.

## File yang berubah

- `data/README_data.md` — metadata dan cara memperoleh snapshot yang faktual.
- `progress/T-02_dataset.md` — rekam langkah dan hasil verifikasi.
- `README.md` — baris status T-02.
- `docs/log_ai/azizul_rizki_mahadi.md` — log sesi AI.
- `progress/agent_identity.md` — pencatatan identitas sesi.

## Tindak lanjut

- Tidak ada untuk T-02; data mentah tetap lokal dan tidak di-commit.
