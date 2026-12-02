> Kembali ke [indeks ticket](README.md).
> Pemilik: **Abdul Hafidz**. Aturan kepemilikan: `AGENTS.md` Bagian 3.

# T-01 — Verifikasi repositori dan lingkungan kerja

| | |
|---|---|
| **Pemilik** | Abdul Hafidz |
| **Prasyarat** | T-00 selesai |
| **Estimasi** | 30–45 menit |

**Tujuan:** memastikan repo dan lingkungan Python jalan, dan semua anggota bisa membukanya.

**Langkah:**
1. Jalankan `python3 -m venv .venv`, aktifkan, lalu `pip install -r requirements.txt`.
2. Jalankan `jupyter --version` dan pastikan notebook bisa dibuka.
3. Cek `.gitignore` sudah menutup `.venv/`, `data/raw/*.csv`, model biner, dan kredensial.
4. Bagikan folder repo ke 4 anggota lain (lewat media yang disepakati; **jangan push**).
5. Catat hasil verifikasi dan tanggal di `docs/konsultasi.md` baris pertama (status awal).
6. Setelah paket terpasang, jalankan `pip freeze > requirements.txt` agar versi terkunci.

**Output:**
- `requirements.txt` berisi versi nyata hasil freeze.
- `docs/konsultasi.md` terisi satu baris verifikasi.
- `progress/T-01_verifikasi-lingkungan.md`.

**DoD:**
- [ ] `python -c "import pandas, sklearn, matplotlib, seaborn"` tidak error.
- [ ] `jupyter --version` menghasilkan output yang disalin ke progress doc.
- [ ] Semua anggota tercatat sudah menerima repo.
- [ ] Tidak ada file rahasia yang ikut ter-commit.

**File yang boleh diubah:** `requirements.txt`, `docs/konsultasi.md` (append), `.gitignore`.
