#!/usr/bin/env python3
"""15-second independent verification of TrackQuant UK 60-day OOS pre-race derived probabilities.

Usage:
  python3 verify_uk_sample.py
  # Or pass a local copy / URL:
  python3 verify_uk_sample.py https://pacequant.com/uk/samples/uk_60d_oos_sample.csv
"""

from __future__ import annotations

import sys
import numpy as np
import pandas as pd

DEFAULT_URL = "https://pacequant.com/uk/samples/uk_60d_oos_sample.csv"


def main() -> None:
    src = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_URL
    df = pd.read_csv(src)
    df["race_key"] = df["race_date"] + "|" + df["course"] + "|" + df["off_time"].astype(str)

    # 1. Verify race-simplex probability integrity
    psums = df.groupby("race_key")["p_ens"].sum()
    max_err = float((psums - 1.0).abs().max())
    print(f"Loaded {len(df):,} runners across {df['race_key'].nunique():,} races "
          f"({df['race_date'].min()} -> {df['race_date'].max()})")
    print(f"Max |sum(p_ens) - 1.0| across all races: {max_err:.6f}")

    # 2. Compute overall & per-code Race LogLoss + Top-1 / Strong Consensus Top-1 strike rate
    print("\n--- Out-of-Sample Calibration & Race LogLoss (Zero Odds Input) ---")
    for label, g in [("ALL", df)] + [(c, x) for c, x in df.groupby("code")]:
        w = g[g["won"] == 1]
        race_ll = float(w.groupby("race_key")["p_ens"].apply(lambda s: -np.log(np.clip(s.values, 1e-6, 1.0)).mean()).mean())
        top1 = g[g["model_rank"] == 1]
        unan = g[g["unanimous_top1"] == 1]
        exp_wins = float(g["p_ens"].sum())
        act_wins = float(g["won"].sum())
        print(
            f"{label:10s} | races={g['race_key'].nunique():4d} | RaceLL={race_ll:.5f} | "
            f"Top1={top1['won'].mean()*100:5.2f}% | HighConv={unan['won'].mean()*100 if len(unan) else 0:5.2f}% (n={len(unan):4d}) | "
            f"Calib(Exp/Act)={exp_wins:.1f}/{act_wins:.0f}"
        )

    # 3. Probability decile calibration table (Expected vs Actual Win %)
    df["prob_bin"] = pd.qcut(df["p_ens"], q=8, duplicates="drop")
    cal = df.groupby("prob_bin", observed=True).agg(
        runners=("won", "size"),
        mean_pred_pct=("p_ens", lambda s: round(s.mean() * 100, 2)),
        actual_win_pct=("won", lambda s: round(s.mean() * 100, 2)),
    )
    print("\n--- Probability Calibration by Octile ---")
    print(cal.to_string())


if __name__ == "__main__":
    main()
