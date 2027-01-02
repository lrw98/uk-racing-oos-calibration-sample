# UK & Ireland Horse Racing Zero-Odds Probability Calibration Sample (60 Days · 2,013 Races)

Pre-race, odds-free calibrated win probabilities and zero-margin decimal Fair Odds (`1/p`) across **2,013 GB & Ireland horse races (`19,104` runners, `2026-10-23` – `2026-12-22`)**, produced by TrackQuant's walk-forward rating engine trained strictly on pre-`2025-03-31` historical data (zero closing SP, live odds, or proprietary media ratings).

## 15-Second Independent Verification

```bash
python3 verify_uk_sample.py
```

Or load the 60-day OOS CSV (`1.4 MB`, zero login) directly in Python / pandas:

```python
import pandas as pd

df = pd.read_csv("https://pacequant.com/uk/samples/uk_60d_oos_sample.csv")
print(df[["race_date", "course", "horse_name", "p_ens", "fair_odds", "won"]].head())
```

## Published Derived Schema (Zero Odds Input · Zero Sub-Model Leakage)
- **`p_ens`**: Final pre-race calibrated win probability summing to `1.0` per race (`max |sum(p_ens) - 1.0| = 0.000003`)
- **`fair_odds`**: Zero-margin decimal Fair Odds (`1 / p_ens`)
- **`model_rank`**: Per-race probability rank (`1` = top rated)
- **`unanimous_top1`**: High-conviction top-rated consensus flag (`1` or `0`)
- **`won`**: Official race outcome (`1` = winner, `0` = otherwise)

## Out-of-Sample Calibration Summary (`2,013` Races · `19,104` Runners)

| Code | Races | Odds-Free Race LL | Top-1 Win % | High-Conviction Top-1 % (`n`) | Expected / Actual Wins |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **All Codes** | `2,013` | `1.84664` | `32.44%` | **`37.92%`** (`1,155`) | `2,013.0 / 2,014` |
| **Flat All-Weather** | `736` | `1.90906` | `32.34%` | **`37.56%`** (`426`) | `736.0 / 736` |
| **Hurdle** | `687` | `1.79539` | `33.92%` | **`42.75%`** (`393`) | `687.0 / 687` |
| **Chase** | `392` | `1.73424` | `30.36%` | `31.34%` (`217`) | `392.0 / 393` |
| **Flat Turf** | `111` | `2.07024` | `33.33%` | `41.67%` (`48`) | `111.0 / 111` |
| **NH Flat (Bumper)** | `87` | `1.94448` | `29.89%` | `30.99%` (`71`) | `87.0 / 87` |

### Probability Calibration by Octile (`2,388` Runners per Bin)

| Predicted Win % Bin | Mean Pred % | Actual Win % |
| :--- | :---: | :---: |
| `0.00% – 1.47%` | `0.69%` | `1.17%` |
| `1.47% – 3.15%` | `2.32%` | `2.30%` |
| `3.15% – 4.99%` | `4.05%` | `3.48%` |
| `4.99% – 7.23%` | `6.06%` | `6.49%` |
| `7.23% – 10.00%` | `8.54%` | `9.25%` |
| `10.00% – 14.00%` | `11.86%` | `11.64%` |
| `14.00% – 21.20%` | `17.21%` | `17.46%` |
| `21.20% – 90.70%` | `33.57%` | `32.54%` |

*(Combining our odds-free baseline with closing market prices improves out-of-sample Race LogLoss from `1.72884` to **`1.72523`** (`Δ = -0.00361` overall). Join `(race_date, course, horse_name)` directly against your own public exchange archive to verify independently.)*

## Live Pre-Race Daily CSV & JSON API
- **Daily Pre-Race CSV & Self-Serve API Keys**: [https://pacequant.com/uk/developers](https://pacequant.com/uk/developers)
- **Free 90-Course Empirical Draw & Going Tables**: [https://pacequant.com/uk/courses](https://pacequant.com/uk/courses)
- **Full 10,073-Race Walk-Forward Benchmark**: [https://pacequant.com/uk/history](https://pacequant.com/uk/history)
- **Public Live Level-Stakes ROI & CLV Scoreboard (SHA-256 Sealed)**: [https://pacequant.com/uk/scoreboard](https://pacequant.com/uk/scoreboard) · [SHA-256 Proof Vault](https://pacequant.com/uk/proof)

---
*18+ Independent sports data and quantitative statistical research software only — not a bookmaker and not wagering advice. UK BeGambleAware: `0808 8020 133` | Ireland GamblingCare.ie: `1800 936 725`.*

---

## Live Remote HTTP MCP, OpenAPI 3.1 & Pre-Race Calibrated CSV / Fair-Odds API

Connect Claude, Cursor, Python scripts, or quantitative research agents directly to the live **PaceQuant UK & Ireland** probability & Fair-Odds engine:

- **Developer & Pro API Portal (`£79` Developer · `£149` Creator · `£239` Agent Team Pro — 100% one-time 30d passes, zero auto-renew)**: [https://pacequant.com/uk/developers](https://pacequant.com/uk/developers)
- **Global Multi-Market API (`$0` Sandbox · `US$99` Developer 100K · `US$299` Agent Team Pro 300K)**: [https://pacequant.com/developers](https://pacequant.com/developers)
- **Remote Streamable-HTTP MCP Server** (keyless `get_scoreboard_benchmark` & `get_free_showcase_race`; Bearer `get_live_fair_odds`): `POST https://pacequant.com/uk/api/mcp`
- **OpenAPI 3.1 Schema**: [https://pacequant.com/uk/api/v1/openapi.json](https://pacequant.com/uk/api/v1/openapi.json)
- **Public SHA-256 Flat-Stake & CLV Scoreboard**: [https://pacequant.com/uk/scoreboard](https://pacequant.com/uk/scoreboard)
- **Official MCP Registry**: [`io.github.lrw98/pacequant-uk-racing-mcp`](https://registry.modelcontextprotocol.io/v0/servers?search=pacequant-uk-racing-mcp)
- **Verified Maintainer Listing (`mcptry.com`)**: [https://mcptry.com/servers/io.github.lrw98/pacequant-uk-racing-mcp](https://mcptry.com/servers/io.github.lrw98/pacequant-uk-racing-mcp)
