# Sumber Dataset

## Metadata

| Isian | Nilai |
|---|---|
| Nama pada halaman Kaggle saat diakses | Formula 1 World Championship (1950–2024) |
| Snapshot yang digunakan | Kaggle version 10; `races.csv` terverifikasi mencakup 1950–2020 |
| Tautan Kaggle | [Dataset](https://www.kaggle.com/datasets/rohanrao/formula-1-world-championship-1950-2020) · [version 10](https://www.kaggle.com/datasets/rohanrao/formula-1-world-championship-1950-2020/versions/10) |
| Sumber asli | Ergast Developer API / Motor Racing Data (disebut pada bagian Acknowledgements halaman Kaggle) |
| Lisensi Kaggle | CC0: Public Domain ([CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/)) |
| Tanggal akses | 2026-12-02 |
| Cara memperoleh | KaggleHub dengan handle versi `rohanrao/formula-1-world-championship-1950-2020/versions/10`; enam CSV yang diperlukan disalin ke `data/raw/` |
| Jumlah file yang disimpan | 6 CSV: `results.csv`, `races.csv`, `constructors.csv`, `circuits.csv`, `drivers.csv`, `qualifying.csv` |

Halaman Kaggle saat ini menjelaskan dataset hingga 2024. Untuk mempertahankan snapshot
sesuai rentang proyek, yang diunduh adalah **version 10**; tahun pada `races.csv`
diverifikasi secara lokal sebagai 1950–2020. Dataset analisis proyek tetap dibatasi ke
era 2014–2020 sesuai rancangan.

## Berkas

| Berkas | Isi | Dipakai untuk |
|---|---|---|
| `results.csv` | hasil balapan per pembalap | target `podium`, `grid`, `driver_form` |
| `races.csv` | tahun, round, sirkuit, tanggal | filter era, urutan waktu, `circuitId` |
| `constructors.csv` | nama tim | fitur `constructor` |
| `circuits.csv` | nama dan negara sirkuit | interpretasi dan demo |
| `drivers.csv` | identitas pembalap | hanya identitas; **bukan fitur model** |
| `qualifying.csv` | posisi kualifikasi | opsional, bukan input yang disepakati saat ini |

## Cara memperoleh snapshot yang sama

`scripts/download_data.py` tetap dapat dipakai dengan Kaggle CLI untuk mengunduh versi
terbaru dan `--check` untuk memeriksa enam berkas. Untuk snapshot historis yang dipakai
di ticket ini, gunakan handle versi KaggleHub berikut. KaggleHub harus tersedia di
lingkungan Python; tidak ditambahkan ke `requirements.txt`.

```python
from pathlib import Path
from tempfile import TemporaryDirectory
import shutil

import kagglehub

required = [
    "results.csv",
    "races.csv",
    "constructors.csv",
    "circuits.csv",
    "drivers.csv",
    "qualifying.csv",
]
raw = Path("data/raw")

with TemporaryDirectory(prefix="f1-kaggle-v10-") as temp_dir:
    source = Path(
        kagglehub.dataset_download(
            "rohanrao/formula-1-world-championship-1950-2020/versions/10",
            output_dir=temp_dir,
        )
    )
    raw.mkdir(parents=True, exist_ok=True)
    for name in required:
        shutil.copy2(source / name, raw / name)
```

Jika KaggleHub belum terpasang, pasang di lingkungan Python lokal dengan
`python -m pip install kagglehub`; jangan simpan token Kaggle di repositori.

Jalankan pemeriksaan dari akar repositori:

```powershell
python scripts/download_data.py --check
```

Data mentah tetap lokal dan tidak di-commit. `.gitignore` mengabaikan `data/raw/*`.

## Etika dan UU PDP

- Dataset publik berisi catatan historis olahraga. Penggunaan di sini terbatas pada
  tugas analisis pembelajaran mesin; hasilnya bukan dasar keputusan atas individu.
- Nama, tanggal lahir, kewarganegaraan, dan atribut pribadi lain pada `drivers.csv`
  tidak digunakan sebagai fitur model. Fitur mengikuti daftar yang disepakati proyek.
- Data mentah diunduh langsung dari Kaggle ke lingkungan lokal; tidak diunggah ke layanan
  AI dan tidak dimasukkan ke Git. Status publik dataset tidak dianggap sebagai
  pengecualian otomatis dari kewajiban privasi atau UU PDP.
- Jika kelompok memakai data primer di luar dataset ini, persetujuan sumber data harus
  didokumentasikan.
