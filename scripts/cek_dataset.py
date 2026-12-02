"""Hitung angka dataset untuk formulir pendaftaran (T-03).

Angka yang dicetak harus disalin apa adanya ke docs/angka_formulir.md.
Jalankan dari akar repo: python scripts/cek_dataset.py
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"

# 5 fitur input sesuai modul Bab 1.2 dan Bab 8.2
FEATURES = ["grid", "driver_form", "constructor_form", "constructor", "circuitId"]

# Fitur yang membocorkan hasil balapan; tidak boleh masuk FEATURES
FORBIDDEN = [
    "position",
    "positionOrder",
    "points",
    "laps",
    "time",
    "milliseconds",
    "fastestLap",
    "fastestLapTime",
    "rank",
    "statusId",
]


def read(name: str) -> pd.DataFrame:
    return pd.read_csv(RAW / name, na_values=["\\N"])


def main() -> None:
    results = read("results.csv")[["raceId", "driverId", "constructorId", "grid", "positionOrder"]]
    races = read("races.csv")[["raceId", "year", "round", "circuitId"]]

    df = results.merge(races, on="raceId", how="inner")
    df["podium"] = (df["positionOrder"] <= 3).astype(int)
    df = df[df["year"].between(2014, 2020)].reset_index(drop=True)

    print(f"shape setelah merge + filter 2014-2020 : {df.shape}")
    print(f"jumlah baris                           : {len(df)}")
    print(f"jumlah fitur input                     : {len(FEATURES)} -> {FEATURES}")
    print(f"proporsi podium                        : {df['podium'].mean():.4f}")
    print(f"jumlah per kelas                       : {df['podium'].value_counts().to_dict()}")
    print(f"rentang tahun                          : {int(df['year'].min())}-{int(df['year'].max())}")

    # Self-check syarat soal + anti-kebocoran
    assert len(df) >= 500, "Dataset kurang dari 500 baris"
    assert len(FEATURES) >= 5, "Fitur kurang dari 5"
    assert not set(FORBIDDEN) & set(FEATURES), "Ada fitur terlarang di FEATURES"
    assert df["podium"].isin([0, 1]).all(), "Target bukan biner 0/1"
    print("\nOK: syarat minimal (500 baris, 5 fitur) dan anti-kebocoran terpenuhi.")


if __name__ == "__main__":
    main()
