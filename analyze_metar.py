"""Analyze normalized weather observations (illustrative METAR/SPECI-style CSV)."""
from __future__ import annotations
import argparse
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

REQUIRED = ["timestamp", "station", "wind_speed_kt", "gust_kt"]

def analyze(input_file: Path, output_dir: Path) -> pd.DataFrame:
    df = pd.read_csv(input_file)
    missing = set(REQUIRED) - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")
    df["timestamp"] = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
    for col in ["wind_speed_kt", "gust_kt"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    df = df.dropna(subset=["timestamp", "station", "wind_speed_kt"])
    df = df[df["wind_speed_kt"].ge(0)]
    df["gust_excess_kt"] = (df["gust_kt"] - df["wind_speed_kt"]).clip(lower=0)
    df["month"] = df["timestamp"].dt.to_period("M").astype(str)
    output_dir.mkdir(parents=True, exist_ok=True)
    summary = df.groupby("station", as_index=False).agg(
        observations=("wind_speed_kt", "size"),
        avg_wind_kt=("wind_speed_kt", "mean"),
        p95_wind_kt=("wind_speed_kt", lambda x: x.quantile(.95)),
        gust_reports=("gust_kt", "count"),
        max_gust_kt=("gust_kt", "max"),
    )
    summary.to_csv(output_dir / "station_summary.csv", index=False)
    monthly = df.groupby(["station", "month"], as_index=False)["wind_speed_kt"].mean()
    monthly.to_csv(output_dir / "monthly_wind.csv", index=False)
    fig, ax = plt.subplots(figsize=(9, 4.5))
    for station, group in monthly.groupby("station"):
        ax.plot(group["month"], group["wind_speed_kt"], marker="o", label=station)
    ax.set(xlabel="Month (UTC)", ylabel="Average reported wind (kt)", title="Monthly mean reported wind")
    ax.tick_params(axis="x", rotation=35)
    ax.legend()
    fig.tight_layout()
    fig.savefig(output_dir / "monthly_wind.png", dpi=160)
    plt.close(fig)
    return summary

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("csv", type=Path)
    p.add_argument("--output", type=Path, default=Path("outputs"))
    args = p.parse_args()
    print(analyze(args.csv, args.output).to_string(index=False))
