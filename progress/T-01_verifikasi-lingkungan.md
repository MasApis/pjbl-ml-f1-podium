# T-01 — Verifikasi repositori dan lingkungan kerja

| | |
|---|---|
| Pemilik | Abdul Hafidz |
| Agent/model | OpenCode — DeepSeek V4.1 Flash Free |
| Tanggal mulai | 2026-12-02 21:11 |
| Tanggal selesai | 2026-12-02 21:22 |
| Commit | `dbfa583` |
| Status | `selesai` |

## Tujuan

Memastikan repositori dan lingkungan Python berjalan di mesin anggota, semua dependensi
terpasang dengan versi terkunci, Jupyter dan notebook bisa dipakai, serta tidak ada file
rahasia yang berpotensi ikut ter-commit.

## Prasyarat dan input

- Ticket prasyarat: T-00 — status `selesai` di `README.md`.
- File/data yang dibaca: `requirements.txt`, `.gitignore`, `docs/konsultasi.md`,
  `progress/TEMPLATE.md`, `tickets/T-01_verifikasi-repositori-dan-lingkungan-kerja.md`.

## Langkah yang benar-benar dijalankan

1. `python3 -m venv .venv`
2. `.venv/bin/python -m pip install --upgrade pip`
3. `.venv/bin/python -m pip install -r requirements.txt`
4. Cek import: `.venv/bin/python -c "import pandas, sklearn, matplotlib, seaborn; ..."`
5. Cek Jupyter: `.venv/bin/jupyter --version`
6. Uji notebook bisa dieksekusi: jalankan satu sel `import pandas, sklearn, matplotlib,
   seaborn` memakai `nbclient.NotebookClient` (kernel `python3`).
7. Cek `.gitignore`: `git check-ignore -v .venv/bin/python data/raw/f1.csv
   models/model.joblib kaggle.json .env`
8. Kunci versi: `.venv/bin/python -m pip freeze > requirements.txt`
9. Bagikan repo ke 4 anggota lewat **git clone lokal** pada 2026-12-02 (Azizul Rizki
   Mahadi, Muhammad Al Fikri Akbar, Farhan Dwi Saputra, Alfa Julyana). Keempatnya
   menerima repo; belum mencoba `pip install` di mesin masing-masing.

## Output

| Path | Isi | Status |
|---|---|---|
| `requirements.txt` | hasil `pip freeze`, 124 paket dengan versi `==` | diperbarui |
| `docs/konsultasi.md` | satu baris verifikasi status awal | diperbarui |
| `progress/T-01_verifikasi-lingkungan.md` | dokumen ini | dibuat |

## Angka/hasil penting

| Metrik | Nilai | Sumber |
|---|---|---|
| Python | 3.12.3 (`/usr/bin/python3`) | `python3 --version` |
| pandas | 3.1.2 | output import |
| scikit-learn | 1.9.1 | output import |
| matplotlib | 3.11.2 | output import |
| seaborn | 0.13.2 | output import |
| Jupyter core | `jupyter_core` 5.9.1, `jupyterlab` 4.6.6, `notebook` 7.6.5, `nbconvert` 7.17.2, `nbclient` 0.11.0 | `jupyter --version` |
| Paket terkunci di `requirements.txt` | 124 baris | `wc -l requirements.txt` |
| Anggota penerima repo | 4 orang via git clone lokal (belum mencoba install) | laporan Abdul Hafidz |

## Keputusan yang ditanyakan ke manusia

| Pertanyaan | Jawaban | Tanggal |
|---|---|---|
| Saya mewakili siapa? | Abdul Hafidz | 2026-12-02 |
| Bagikan folder repo ke 4 anggota lewat media apa? | git clone lokal; keempat anggota menerima, belum mencoba install | 2026-12-02 |
| Tutup T-01 sekarang atau tunggu 4 anggota verifikasi install? | Tutup `selesai`; verifikasi dependensi di mesin anggota dicatat sebagai tindak lanjut | 2026-12-02 |

## Verifikasi

```bash
.venv/bin/python -c "import pandas, sklearn, matplotlib, seaborn; print('pandas', pandas.__version__); print('scikit-learn', sklearn.__version__); print('matplotlib', matplotlib.__version__); print('seaborn', seaborn.__version__)"
.venv/bin/jupyter --version
git check-ignore -v .venv/bin/python data/raw/f1.csv models/model.joblib kaggle.json .env
```

Hasil:

```text
pandas 3.1.2
scikit-learn 1.9.1
matplotlib 3.11.2
seaborn 0.13.2

Selected Jupyter core packages...
IPython          : 9.19.1
ipykernel        : 7.4.0
ipywidgets       : 8.1.9
jupyter_client   : 8.10.0
jupyter_core     : 5.9.1
jupyter_server   : 2.21.1
jupyterlab       : 4.6.6
nbclient         : 0.11.0
nbconvert        : 7.17.2
nbformat         : 5.11.1
notebook         : 7.6.5
qtconsole        : not installed
traitlets        : 5.16.1

.gitignore:2:.venv/	.venv/bin/python
.gitignore:9:data/raw/*	data/raw/f1.csv
.gitignore:16:*.joblib	models/model.joblib
.gitignore:25:kaggle.json	kaggle.json
.gitignore:23:.env	.env
exit=0
```

Uji eksekusi notebook (`nbclient`) menghasilkan `notebook-ok`. `git status --short` setelah
`.venv` dibuat tidak menampilkan `.venv/` (ter-ignore).

## Kendala dan solusi

- `.venv/` belum ada, dibuat ulang dengan `python3 -m venv .venv`.
- Langkah 4 ticket dijalankan manusia (Abdul Hafidz) lewat git clone lokal. Agent tidak
  bisa memverifikasi mesin anggota; keempat anggota baru menerima dan belum mencoba
  install.
- `qtconsole` tidak terpasang; tidak dibutuhkan untuk notebook dan tidak ada di
  `requirements.txt`.

## File yang berubah

- `requirements.txt` — diganti hasil `pip freeze` (versi terkunci).
- `docs/konsultasi.md` — ditambah satu baris verifikasi status awal.
- `progress/T-01_verifikasi-lingkungan.md` — dokumen progress ticket ini.

## Tindak lanjut

- [x] Ketua membagikan folder repo ke 4 anggota (git clone lokal, 2026-12-02).
- [ ] Keempat anggota menjalankan `pip install -r requirements.txt` dan melaporkan hasil
  import `pandas, sklearn, matplotlib, seaborn` di mesinnya. Kalau ada yang gagal, buka
  ticket perbaikan lingkungan.
