"""Unduh dan periksa dataset Formula 1 (Kaggle) untuk proyek PjBL ML.

Pemakaian:
    python scripts/download_data.py                 # unduh via Kaggle CLI
    python scripts/download_data.py --check         # hanya periksa CSV
    python scripts/download_data.py --slug <slug>   # dataset Kaggle lain

Butuh Kaggle CLI + kredensial (~/.kaggle/kaggle.json). Jangan pernah menaruh
kaggle.json di dalam repositori.
"""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
DEFAULT_SLUG = "rohanrao/formula-1-world-championship-1950-2020"
REQUIRED = [
    "results.csv",
    "races.csv",
    "constructors.csv",
    "circuits.csv",
    "drivers.csv",
    "qualifying.csv",
]


def check() -> int:
    missing = [name for name in REQUIRED if not (RAW / name).exists()]
    if missing:
        print("CSV belum lengkap di data/raw/:")
        for name in missing:
            print(f"  - {name}")
        print("\nUnduh manual dari Kaggle, ekstrak ke data/raw/, lalu jalankan --check lagi.")
        return 1

    for name in REQUIRED:
        df = pd.read_csv(RAW / name, na_values=["\\N"], nrows=5)
        print(f"{name:20s} kolom={df.shape[1]:2d}  contoh_baris={df.shape[0]}")
    print("\nOK: semua CSV ada dan terbaca dengan na_values=['\\\\N'].")
    return 0


def download(slug: str) -> int:
    if shutil.which("kaggle") is None:
        print("Kaggle CLI tidak ditemukan. Unduh manual:")
        print(f"  https://www.kaggle.com/datasets/{slug}")
        print(f"  Ekstrak CSV ke {RAW}")
        return 1

    RAW.mkdir(parents=True, exist_ok=True)
    cmd = ["kaggle", "datasets", "download", "-d", slug, "-p", str(RAW), "--unzip"]
    print("Menjalankan:", " ".join(cmd))
    subprocess.run(cmd, check=True)
    return check()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--slug", default=DEFAULT_SLUG, help="slug dataset Kaggle")
    parser.add_argument("--check", action="store_true", help="hanya periksa CSV")
    args = parser.parse_args()
    return check() if args.check else download(args.slug)


if __name__ == "__main__":
    sys.exit(main())
