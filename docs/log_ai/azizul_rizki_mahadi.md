# Log Penggunaan AI — Azizul Rizki Mahadi

> Append-only. Satu baris per sesi agent. Jangan menghapus baris orang lain.

| Tanggal | Agent/model | Ticket | Ringkasan prompt | File diubah | Cara verifikasi |
|---|---|---|---|---|---|
| | | | | | |
| 2026-12-02 | Copilot SDK in VS Code (model tidak ditampilkan) | T-02 | Kerjakan ticket unduh dataset Formula 1 dan tulis sumber data; pilih snapshot yang berhenti pada 2020. | `data/README_data.md`, `progress/T-02_dataset.md`, `README.md`, `progress/agent_identity.md`; enam CSV lokal di `data/raw/` | Kaggle version 10 diunduh dan rentangnya diperiksa; `python scripts/download_data.py --check` lulus; enam CSV dibaca penuh dengan `na_values=["\\N"]`; `git check-ignore` mengonfirmasi CSV tidak dilacak Git. |
| 2026-12-02 | Copilot SDK in VS Code (model tidak ditampilkan) | T-03 | Kerjakan data dictionary dan angka nyata untuk formulir pendaftaran; jalankan pemeriksaan dataset dan dokumentasikan hasilnya tanpa mengarang angka. | `data/data_dictionary.md`, `docs/angka_formulir.md`, `progress/T-03_data-dictionary.md`, `progress/agent_identity.md`, `docs/log_ai/azizul_rizki_mahadi.md`, `README.md` | Menjalankan `python scripts/cek_dataset.py`; hasil 2827 baris, 5 fitur, proporsi podium 0.1464, dan self-check anti-kebocoran lulus. |
