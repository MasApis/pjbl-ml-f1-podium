# T-05 — Perumusan masalah, tujuan, dan metrik keberhasilan

| | |
|---|---|
| Pemilik | Abdul Hafidz |
| Agent/model | OpenCode — baidu/ernie-5.5-flash-preview:free |
| Tanggal mulai | 2026-12-03 00:52 |
| Tanggal selesai | 2026-12-03 01:00 |
| Commit | `<diisi setelah commit>` |
| Status | `review` |

## Tujuan

Menetapkan masalah dan ukuran keberhasilan proyek **sebelum** melihat hasil model, agar
metrik tidak dipilih setelah hasil terlihat (menjaga kejujuran sesuai rubrik).

## Prasyarat dan input

- Ticket prasyarat: T-04 (status `selesai` di README).
- File/data yang dibaca: `tickets/T-05_*.md`, `AGENTS.md`, `README.md`,
  `docs/pendaftaran.md`, `docs/angka_formulir.md`, `data/README_data.md`,
  `data/data_dictionary.md`, `docs/log_ai/abdul_hafidz.md`, dan dokumen sumber
  `docs/sumber/Modul_Pengerjaan_PjBL_ML_Prediksi_Podium_F1.docx` (Bab 4.1) serta
  `docs/sumber/Tugas_PjBL_Machine_Learning.pdf`.

## Langkah yang benar-benar dijalankan

1. Membaca aturan dan ticket T-05 sampai selesai; memverifikasi kepemilikan (Abdul Hafidz).
2. Membaca dokumen pendukung dan mengekstrak teks modul (Bab 4.1) dan PDF soal untuk
   menyelaraskan struktur rumusan masalah.
3. Menulis `docs/proposal/01_masalah.md` dengan unsur: latar belakang, rumusan masalah,
   siapa yang membutuhkan, tujuan (4 poin), metrik keberhasilan, non-goals, ruang lingkup.
4. Memakai angka nyata dari `docs/angka_formulir.md` (2.827 baris, proporsi 0,1464) —
   tidak mengarang angka.

## Output

| Path | Isi | Status |
|---|---|---|
| `docs/proposal/01_masalah.md` | Rumusan masalah, tujuan, metrik, non-goals, ruang lingkup | dibuat |
| `progress/T-05_rumusan-masalah.md` | Dokumentasi ticket ini | dibuat |

## Angka/hasil penting

| Metrik | Nilai | Sumber |
|---|---|---|
| Jumlah baris (2014–2020) | 2827 | `docs/angka_formulir.md` |
| Proporsi kelas podium | 0.1464 | `docs/angka_formulir.md` |
| Jumlah fitur input | 5 | `docs/angka_formulir.md` |

> Angka di atas disalin dari `docs/angka_formulir.md` (hasil T-02/T-03), bukan karangan.

## Keputusan yang ditanyakan ke manusia

| Pertanyaan | Jawaban | Tanggal |
|---|---|---|
| (tidak ada) | | |

## Verifikasi

```bash
# 1. File output ada
ls -l docs/proposal/01_masalah.md
# 2. Cek unsur wajib ada di dalam file
grep -c "yang tidak termasuk ruang lingkup" docs/proposal/01_masalah.md
grep -c "ROC-AUC" docs/proposal/01_masalah.md
```

Hasil:

```text
-rw-rw-r-- 1 masapis masapis 4392 Dec  3 00:59 docs/proposal/01_masalah.md
1
3
```

## Kendala dan solusi

- `docs/data_dictionary.md` tidak ada; definisi fitur dibaca dari `data/data_dictionary.md`.
  Tidak menghalangi pengerjaan.

## File yang berubah

- `docs/proposal/01_masalah.md` — output utama ticket.
- `progress/T-05_rumusan-masalah.md` — dokumentasi ticket.
- `docs/log_ai/abdul_hafidz.md` — log sesi (append).
- `README.md` — satu baris status T-05.

## Tindak lanjut

- [ ] Isi hash commit setelah commit.
- [ ] T-08 (rakit proposal) akan memakai file ini sebagai bagian 2–3 proposal.