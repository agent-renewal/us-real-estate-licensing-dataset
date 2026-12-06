#!/usr/bin/env python3
"""
Reproducible scoring verification script for the 2026 U.S. Real Estate License
Renewal Burden Index (50 States + Washington, D.C.).

Methodology Weights:
  - Annualized Renewal Fee (USD/yr) : 25%
  - Annualized CE Hours (hrs/yr)    : 25%
  - Renewal Cycle Frequency (1/yr)  : 15%
  - Statutory Grace Period (days)   : 15% (reverse-scored: shorter = higher burden)
  - Late Penalty (USD)              : 10%
  - Late Penalty Share (% of fee)   : 10%

Usage:
  python scripts/compute_burden_index.py
"""

from pathlib import Path
import pandas as pd

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "renewal_burden_index_2026.csv"

WEIGHTS = {
    "fee": 0.25,
    "ce": 0.25,
    "freq": 0.15,
    "grace": 0.15,
    "late_usd": 0.10,
    "late_pct": 0.10,
}


def minmax(series: pd.Series, reverse: bool = False) -> pd.Series:
    lo, hi = series.min(), series.max()
    if hi == lo:
        return pd.Series(0.0, index=series.index)
    if reverse:
        return 100.0 * (hi - series) / (hi - lo)
    return 100.0 * (series - lo) / (hi - lo)


def main() -> None:
    df = pd.read_csv(DATA_PATH, keep_default_na=False)
    ann_fee = df["annualized_fee_usd"]
    ann_ce = df["annualized_ce_hours"]
    freq = 1.0 / df["cycle_years"]
    late_pct = df["late_penalty_share_pct"]

    score = (
        WEIGHTS["fee"] * minmax(ann_fee)
        + WEIGHTS["ce"] * minmax(ann_ce)
        + WEIGHTS["freq"] * minmax(freq)
        + WEIGHTS["grace"] * minmax(df["grace_period_days"], reverse=True)
        + WEIGHTS["late_usd"] * minmax(df["late_penalty_usd"])
        + WEIGHTS["late_pct"] * minmax(late_pct)
    ).round(1)

    df["recomputed_score"] = score
    df["delta"] = (df["recomputed_score"] - df["burden_index_score"]).abs().round(2)

    print(f"Loaded {len(df)} jurisdictions from {DATA_PATH.name}")
    print(f"Max absolute score delta vs published dataset: {df['delta'].max():.2f} pts\n")
    print("Top 10 Most Burdensome States (2026):")
    cols = [
        "rank",
        "state",
        "state_abbr",
        "burden_index_score",
        "recomputed_score",
        "ten_year_fee_usd",
        "annualized_ce_hours",
    ]
    print(df.sort_values("rank")[cols].head(10).to_string(index=False))


if __name__ == "__main__":
    main()
