# T-04 — Pendaftaran metode dan dataset

| | |
|---|---|
| Pemilik | Abdul Hafidz |
| Agent/model | OpenCode — DeepSeek V4.1 Flash Free |
| Tanggal mulai | 2026-12-03 00:05 |
| Tanggal selesai | 2026-12-03 00:15 |
| Commit | `<diisi setelah commit>` |
| Status | `review` |

## Tujuan

Mengunci metode, dataset, dan topik di kelas sesuai aturan dosen dengan mengisi
`docs/pendaftaran.md` (Lampiran A), mengirim Google Form + unggah bukti ke Google
Classroom, serta menyimpan tangkapan layar bukti pengiriman.

## Prasyarat dan input

- Ticket prasyarat: T-03, status `selesai` di `README.md` (commit `d412c6f`).
- File/data yang dibaca: `AGENTS.md`, `tickets/README.md`,
  `tickets/T-04_pendaftaran-metode-dan-dataset.md`, `README.md`,
  `progress/agent_identity.md`, `progress/TEMPLATE.md`, `docs/pendaftaran.md`,
  `docs/angka_formulir.md`, `data/README_data.md`, `progress/T-03_data-dictionary.md`.

## Langkah yang benar-benar dijalankan

1. Konfirmasi identitas ("Saya mewakili siapa?") → Abdul Hafidz; cek izin
   (pemilik T-04 = Abdul Hafidz → DIIZINKAN).
2. Baca ticket T-04 sampai selesai; cek prasyarat T-03 = `selesai` di README.
3. Baca `docs/angka_formulir.md` sebagai sumber angka wajib, `data/README_data.md`
   untuk lisensi + tautan Kaggle, dan progress T-03 untuk konteks.
4. Coba verifikasi ulang angka dengan `python3 scripts/cek_dataset.py` → GAGAL:
   `FileNotFoundError ... data/raw/results.csv` karena `data/raw/` kosong di mesin ini
   (CSV Kaggle sengaja tidak di-commit, lihat `.gitignore`/`data/README_data.md`).
   Solusi: angka disalin apa adanya dari `docs/angka_formulir.md`, yang isinya adalah
   output nyata script saat T-03 dijalankan di mesin yang punya snapshot data.
5. Isi `docs/pendaftaran.md`: tautan Kaggle + version 10, lisensi CC0, jumlah baris 2827,
   jumlah fitur 5 dengan daftar fitur, target `podium`, alasan pemilihan metode 4 kalimat
   (bahasa sendiri, bukan salinan modul), dan status alokasi = `menunggu`.
6. Langkah pengiriman form + unggah bukti TIDAK dikerjakan agent (unggahan = manusia,
   AGENTS.md §5). Ditandai sebagai tindak lanjut untuk manusia.

## Output

| Path | Isi | Status |
|---|---|---|
| `docs/pendaftaran.md` | isian Lampiran A lengkap + status alokasi `menunggu` | diperbarui |
| `docs/bukti/pendaftaran_YYYYMMDD.png` | tangkapan layar form terkirim | belum ada — diunggah manusia |
| `progress/T-04_pendaftaran.md` | catatan pelaksanaan T-04 | dibuat |

## Angka/hasil penting

| Metrik | Nilai | Sumber |
|---|---|---|
| Jumlah baris (2014–2020) | 2827 | `docs/angka_formulir.md` (output nyata `scripts/cek_dataset.py`, dijalankan saat T-03) |
| Jumlah fitur input | 5 | `docs/angka_formulir.md` |
| Daftar fitur | `grid`, `driver_form`, `constructor_form`, `constructor`, `circuitId` | `docs/angka_formulir.md` |
| Proporsi kelas podium | 0.1464 (414 dari 2827) | `docs/angka_formulir.md` |
| Rentang tahun | 2014–2020 | `docs/angka_formulir.md` |
| Lisensi dataset | CC0: Public Domain | `data/README_data.md` |
| Snapshot Kaggle | version 10 (1950–2020) | `data/README_data.md` |

## Keputusan yang ditanyakan ke manusia

| Pertanyaan | Jawaban | Tanggal |
|---|---|---|
| Tidak ada keputusan terbuka. Metode, dataset, dan topik sudah dikunci AGENTS.md dan ticket. | Tidak ada | 2026-12-03 |

## Verifikasi

```bash
python3 scripts/cek_dataset.py   # gagal di mesin ini (data/raw/ kosong), lihat kendala
git --no-pager diff docs/pendaftaran.md
```

Hasil:

```text
FileNotFoundError: [Errno 2] No such file or directory:
'/home/masapis/Projects/pjbl-ml-f1-podium/data/raw/results.csv'

# diff docs/pendaftaran.md: semua placeholder angka diganti dengan nilai dari
# docs/angka_formulir.md; tidak ada angka lain yang ditambahkan.
```

Pemeriksaan silang angka (dibaca langsung dari kedua file):

| Isian | `docs/angka_formulir.md` | `docs/pendaftaran.md` | Sama? |
|---|---|---|---|
| Jumlah baris | 2827 | 2827 | ya |
| Jumlah fitur | 5 | 5 | ya |
| Daftar fitur | grid, driver_form, constructor_form, constructor, circuitId | sama | ya |
| Target | podium | podium (1 jika positionOrder <= 3) | ya |

## Kendala dan solusi

- `data/raw/` kosong di mesin ini sehingga `scripts/cek_dataset.py` tidak bisa
  dijalankan ulang untuk verifikasi mandiri. Solusi: angka disalin persis dari
  `docs/angka_formulir.md` (output nyata saat T-03), sesuai instruksi di file tersebut.
  Angka tidak dihitung ulang dan tidak diubah.
- Pengiriman Google Form dan tangkapan layar bukti tidak dapat dilakukan agent
  (unggahan ke layanan = manusia, AGENTS.md §5 dan §11). Dibiarkan sebagai tindak lanjut.

## File yang berubah

- `docs/pendaftaran.md` — diisi sesuai Lampiran A dengan angka dari `docs/angka_formulir.md`.
- `progress/T-04_pendaftaran.md` — catatan pelaksanaan ticket ini.
- `progress/agent_identity.md` — satu baris identitas sesi T-04 (append).
- `docs/log_ai/abdul_hafidz.md` — satu baris log AI sesi T-04 (append).
- `README.md` — satu baris status T-04.

## Tindak lanjut

- [ ] **Manusia (ketua):** kirim Google Form pendaftaran dan unggah ke Google Classroom
      sesuai tenggat; isi "Tanggal dan waktu pengiriman" di `docs/pendaftaran.md`.
- [ ] **Manusia (ketua):** simpan tangkapan layar bukti sebagai
      `docs/bukti/pendaftaran_YYYYMMDD.png`.
- [ ] **Manusia (ketua):** perbarui Status alokasi di `docs/pendaftaran.md` setelah
      dosen mengonfirmasi (diterima/ditolak). Kalau ditolak/metode sudah diambil kelompok
      lain: berhenti dan tanya ketua/dosen — jangan mengganti sendiri (AGENTS.md §5).
