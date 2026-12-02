# T-00 — Starter proyek (prasyarat, bukan ticket tim)

| | |
|---|---|
| Pemilik | AI scaffolder (di luar tim) |
| Agent/model | OpenCode — DeepSeek V4.1 Flash Free |
| Tanggal mulai | 2026-12-02 20:40 |
| Tanggal selesai | 2026-12-02 |
| Commit | `8ed874a` |
| Status | `selesai` |

## Tujuan

Menyiapkan starter proyek PjBL ML prediksi podium F1: aturan kerja AI agent yang mengikat
5 anggota, daftar ticket dengan pemilik tunggal, template dokumentasi, struktur folder
sesuai modul, dan README dengan tabel progres.

## Prasyarat dan input

- `docs/sumber/Tugas_PjBL_Machine_Learning.pdf` (soal PjBL)
- `docs/sumber/Modul_Pengerjaan_PjBL_ML_Prediksi_Podium_F1.docx` (modul 14 bab)
- Daftar anggota dari manusia: Abdul Hafidz, Azizul Rizki Mahadi, Muhammad Al Fikri Akbar,
  Farhan Dwi Saputra, Alfa Julyana.

## Keputusan yang ditanyakan ke manusia

| Pertanyaan | Jawaban |
|---|---|
| Siapa ketua kelompok? | Abdul Hafidz |
| Bagaimana pembagian peran 5 orang? | AI mengusulkan, manusia mengoreksi |
| Nama folder/repo? | `pjbl-ml-f1-podium` |
| Bagaimana agent tahu siapa yang diwakili? | Wajib tanya + catat di `progress/agent_identity.md` |
| Dataset dan identitas (NIM/kelas/nomor)? | Placeholder + skrip unduh |

## Langkah yang benar-benar dijalankan

1. Membaca PDF soal (13 bagian + lampiran) dan mengekstrak DOCX modul menjadi teks.
2. Menyiapkan struktur folder `data/`, `notebooks/`, `src/`, `scripts/`, `models/`, `app/`,
   `reports/`, `docs/`, `progress/`, `dist/`.
3. Menyalin kedua dokumen sumber ke `docs/sumber/`.
4. Menulis `AGENTS.md`, folder `tickets/` (indeks + 32 file ticket, termasuk T-00),
   `README.md`.
5. Menulis template: log AI per anggota, lembar AI, lembar kontribusi, konsultasi,
   referensi, pendaftaran, data dictionary, progress.
6. Menulis `scripts/download_data.py` dan `scripts/cek_dataset.py`.
7. Memeriksa sintaks skrip Python dengan `python -m py_compile`.
8. Inisialisasi git dan commit awal (tanpa push).

## Output

| Path | Isi |
|---|---|
| `AGENTS.md` | aturan identitas, kepemilikan ticket/file, git, dokumentasi, ML, AI |
| `tickets/` | indeks + 32 file ticket dengan pemilik, prasyarat, langkah, output, DoD |
| `README.md` | ringkasan proyek, struktur, cara menjalankan, tabel progres |
| `docs/sumber/` | PDF soal + DOCX modul |
| `scripts/*.py` | unduh/cek dataset + hitung angka formulir |
| `docs/*.md` | template lembar AI, kontribusi, konsultasi, referensi, pendaftaran |
| `progress/*` | template progress + identitas agent |

## Angka/hasil penting

Tidak ada eksperimen model pada tahap ini. Jumlah ticket: 32 (T-00 sampai T-31).

## Verifikasi

```bash
python3 -m py_compile scripts/download_data.py scripts/cek_dataset.py
find . -maxdepth 2 -type d | sort
git status --short
```

Hasil:

```text
COMPILE_OK
32 ticket (T-00 sampai T-31), 32 ID unik di README
36 file masuk commit awal 8ed874a
```

## Kendala dan solusi

- `pandoc` tidak tersedia di mesin scaffold, sehingga DOCX diekstrak lewat XML
  (`unzip` + regex). Isi teks tetap terbaca lengkap.
- Dataset belum diunduh karena kredensial Kaggle bukan milik scaffolder; unduhan menjadi
  T-02.

## File yang berubah

Seluruh file starter pada commit awal (lihat `git show --stat HEAD`).

## Revisi 2026-12-02 — Ticket dipecah per file

Atas permintaan pemilik proyek, `TICKETS.md` dihapus dan isinya dipindah ke folder
`tickets/` agar agent hanya membaca satu ticket yang menjadi tugasnya:

- `tickets/README.md` — indeks urutan (T-00 s/d T-31), pemilik, prasyarat, tautan file.
- `tickets/T-XX_<slug>.md` — satu file per ticket, urut ID dan fase.
- Referensi `TICKETS.md` di `AGENTS.md` dan `README.md` diperbarui.
- Isi ticket tidak diubah; hanya lokasi dan pemecahan file.

Commit revisi: `<diisi setelah commit>`.

## Tindak lanjut

- [ ] Ketua memverifikasi starter dan menjalankan T-01.
- [ ] Manusia mengisi `[Kelas]`, `[No]`, dan NIM.
- [ ] Konfirmasi ke dosen apakah kelompok 5 orang diperbolehkan (soal menyebut 3–4).
