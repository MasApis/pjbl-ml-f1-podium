# Sumber Dataset

> Diisi pada T-02. Jangan mengarang lisensi atau tanggal akses.

| Isian | Nilai |
|---|---|
| Nama dataset | Formula 1 World Championship (1950–2020) |
| Tautan Kaggle | `[URL halaman dataset]` |
| Sumber asli | Ergast API / `[konfirmasi dari deskripsi dataset]` |
| Lisensi | `[baca halaman Kaggle]` |
| Tanggal akses | `[YYYY-MM-DD]` |
| Cara memperoleh | `scripts/download_data.py` atau unduh manual + ekstrak ke `data/raw/` |
| Jumlah file | 6 CSV (results, races, constructors, circuits, drivers, qualifying) |

## Berkas

| Berkas | Isi | Dipakai untuk |
|---|---|---|
| `results.csv` | hasil balapan per pembalap | target `podium`, `grid`, `driver_form` |
| `races.csv` | tahun, round, sirkuit, tanggal | filter era, urutan waktu, `circuitId` |
| `constructors.csv` | nama tim | fitur `constructor` |
| `circuits.csv` | nama & negara sirkuit | interpretasi dan demo |
| `drivers.csv` | identitas pembalap | hanya identitas; **bukan fitur** |
| `qualifying.csv` | posisi kualifikasi (opsional) | fitur tambahan bila disepakati |

## Cara memperoleh

```bash
# Opsi 1: Kaggle CLI (kredensial di ~/.kaggle/kaggle.json, jangan di repo)
python scripts/download_data.py
python scripts/download_data.py --check

# Opsi 2: manual
# Unduh ZIP dari halaman Kaggle, ekstrak seluruh CSV ke data/raw/
```

## Etika dan UU PDP

- Dataset bersifat publik dan berisi figur publik (pembalap, tim).
- Atribut pribadi (nama lengkap, tanggal lahir, kewarganegaraan) **tidak** dipakai sebagai
  fitur model.
- Data mentah tidak diunggah ke layanan AI dan tidak di-commit ke Git (lihat `.gitignore`).
- Jika kelompok memakai data primer, wajib melampirkan bukti persetujuan sumber data.
