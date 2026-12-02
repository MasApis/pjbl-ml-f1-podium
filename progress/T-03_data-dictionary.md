# T-03 — Data dictionary dan angka untuk formulir pendaftaran

| | |
|---|---|
| Pemilik | Azizul Rizki Mahadi |
| Agent/model | Copilot SDK in VS Code (model tidak ditampilkan di sesi) |
| Tanggal mulai | 2026-12-02 22:35 |
| Tanggal selesai | 2026-12-02 22:45 |
| Commit | `d412c6f` |
| Status | `selesai` |

## Tujuan

Melengkapi definisi enam kolom yang digunakan atau menjadi target pada T-03 serta
mendokumentasikan angka nyata dari dataset era 2014–2020 untuk formulir pendaftaran.
Penyusunan angka tidak didasarkan pada perkiraan atau nilai contoh.

## Prasyarat dan input

- Ticket prasyarat: T-02, status `selesai` di `README.md`.
- File/data yang dibaca: `AGENTS.md`, `tickets/T-03_data-dictionary-dan-angka-untuk-formulir-pendaftaran.md`,
  `tickets/README.md`, `README.md`, `progress/agent_identity.md`, `data/data_dictionary.md`,
  `scripts/cek_dataset.py`, serta CSV lokal pada `data/raw/`.

## Langkah yang benar-benar dijalankan

1. Membaca T-03, aturan kepemilikan, status T-02, dan konteks file yang boleh diubah.
2. Menjalankan `python scripts/cek_dataset.py` dari akar repositori.
3. Menyalin hasil nyata ke `docs/angka_formulir.md`.
4. Mengganti placeholder pada bagian angka dan kualitas data di `data/data_dictionary.md`.
5. Memeriksa diff, staging eksplisit, dan commit output T-03.
6. Menulis dokumen progres, log AI, identitas sesi, dan baris status README.

## Output

| Path | Isi | Status |
|---|---|---|
| `data/data_dictionary.md` | definisi fitur, sumber, aturan, dan angka ringkas dataset | diperbarui |
| `docs/angka_formulir.md` | perintah, output nyata, dan ringkasan angka formulir | dibuat |
| `progress/T-03_data-dictionary.md` | catatan pelaksanaan dan verifikasi T-03 | dibuat |

## Angka/hasil penting

| Metrik | Nilai | Sumber |
|---|---|---|
| Bentuk data setelah merge dan filter | `(2827, 9)` | output `python scripts/cek_dataset.py` |
| Jumlah baris | 2827 | output `python scripts/cek_dataset.py` |
| Jumlah fitur input | 5 | `FEATURES` pada `scripts/cek_dataset.py` |
| Daftar fitur input | `grid`, `driver_form`, `constructor_form`, `constructor`, `circuitId` | output script |
| Proporsi podium | 0.1464 | `df['podium'].mean()` pada script |
| Jumlah kelas 0 | 2413 | `value_counts()` pada output script |
| Jumlah kelas 1 | 414 | `value_counts()` pada output script |
| Rentang tahun | 2014-2020 | output `python scripts/cek_dataset.py` |

> Salin dari output nyata. Tidak ada angka hasil perkiraan.

## Keputusan yang ditanyakan ke manusia

| Pertanyaan | Jawaban | Tanggal |
|---|---|---|
| Tidak ada keputusan terbuka yang memerlukan perubahan metode, dataset, atau skema. | Tidak ada | 2026-12-02 |

## Verifikasi

```bash
python scripts/cek_dataset.py
git diff --cached --check
git --no-pager diff --stat
```

Hasil:

```text
shape setelah merge + filter 2014-2020 : (2827, 9)
jumlah baris                           : 2827
jumlah fitur input                     : 5 -> ['grid', 'driver_form', 'constructor_form', 'constructor', 'circuitId']
proporsi podium                        : 0.1464
jumlah per kelas                       : {0: 2413, 1: 414}
rentang tahun                          : 2014-2020

OK: syarat minimal (500 baris, 5 fitur) dan anti-kebocoran terpenuhi.
```

## Kendala dan solusi

- Tidak ada kendala dalam pemeriksaan dataset.
- Nilai kosong pada lima fitur ditunda untuk T-10 sesuai pembagian ticket;
  pada T-03 hanya dicatat sebagai belum diperiksa.

## File yang berubah

- `data/data_dictionary.md` — mengisi jumlah baris, proporsi target, dan catatan nilai kosong.
- `docs/angka_formulir.md` — menambahkan output nyata dan ringkasan angka formulir.
- `progress/T-03_data-dictionary.md` — mencatat pelaksanaan dan bukti verifikasi.
- `progress/agent_identity.md` — mencatat identitas sesi T-03.
- `docs/log_ai/azizul_rizki_mahadi.md` — mencatat penggunaan AI untuk T-03.
- `README.md` — memperbarui satu baris status T-03.

## Tindak lanjut

- [ ] Tidak ada tindak lanjut wajib untuk T-03.
- [ ] T-04 dapat dikerjakan oleh Abdul Hafidz setelah T-03 berstatus selesai.
