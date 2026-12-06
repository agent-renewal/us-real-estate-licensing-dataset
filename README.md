# U.S. 50-State Real Estate License Renewal Burden Index & Reciprocity Dataset (2026)

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-005EA2.svg)](https://creativecommons.org/licenses/by/4.0/)
[![Jurisdictions: 51](https://img.shields.io/badge/Jurisdictions-50_States_%2B_D.C.-112E51.svg)](https://agentrenewal.com/burden-index/)
[![Dataset Year: 2026](https://img.shields.io/badge/Data_Year-2026-2E8540.svg)](https://agentrenewal.com/)
[![DOI](https://img.shields.io/badge/DOI-10.34740%2Fkaggle%2Fdsv%2F23602717-005EA2.svg)](https://doi.org/10.34740/kaggle/dsv/23602717)
[![Kaggle](https://img.shields.io/badge/Kaggle-Dataset-20BEFF.svg)](https://www.kaggle.com/dsv/23602717)

**Maintained by:** [Agent Renewal Research Desk](https://agentrenewal.com/)  
**Interactive Explorers:** [2026 Renewal Burden Index](https://agentrenewal.com/burden-index/) · [50-State Reciprocity Checker](https://agentrenewal.com/reciprocity/) · [Renewal Readiness Calculator](https://agentrenewal.com/renewal-checker/) · [Mandatory E&O Insurance Directory](https://agentrenewal.com/real-estate-errors-and-omissions-insurance-by-state/)

![2026 U.S. Real Estate License Renewal Burden Index](assets/burden_index_2026_chart.png)

---

## Overview

This open-data repository provides a structured, reproducible, statutory dataset covering **all 50 U.S. states and Washington, D.C. (51 jurisdictions)** for real estate licensing compliance in **2026**. Every metric is compiled from official state real estate commission statutes, administrative codes, and fee schedules.

It includes two complementary datasets:

1. **`data/renewal_burden_index_2026.csv`** — The **2026 Real Estate License Renewal Burden Index**, scoring and ranking all 51 jurisdictions on a 0–100 composite scale across six normalized statutory compliance dimensions (fees, continuing education hours, cycle frequency, late penalties, and grace periods).
2. **`data/reciprocity_matrix_2026.csv` & `data/reciprocity_matrix_2026.json`** — The **50-State License Reciprocity & Portability Matrix**, cataloging statutory recognition tiers (`Full`, `Mutual Recognition`, `Partial`, `None`), partner state lists, non-resident CE cross-credit rules, pre-licensing hour mandates, application/exam fees, and mandatory Errors & Omissions (E&O) insurance statutes.

---

## Key National Findings (2026)

| Metric | 2026 U.S. Finding | Extremes |
|---|---|---|
| **Jurisdictions Analyzed** | **51** (50 states + D.C.) | — |
| **Mean Composite Burden Score** | **31.14** (Median: **30.6**) | Highest: **North Dakota (57.4)** · Lowest: **Georgia (9.5)** |
| **Mean 10-Year State Renewal Cost** | **$669.29** (state fees only) | Lowest: **Florida ($160)** · Highest: **Connecticut ($2,890)** *(18.1× spread)* |
| **Mean Annualized State Fee** | **$66.94/year** | Highest: **Connecticut ($289.00/yr)** |
| **Mean Annualized CE Requirement** | **9.27 hours/year** | Highest: **Nevada (18.0 hrs/yr)** |
| **Pre-Licensing Education Spread** | Median **75 hours** | Range: **40 hours** to **180 hours** (Texas) |
| **Reciprocity Tiers (51 Jurisdictions)** | **8** Full · **4** Mutual Recognition · **26** Partial · **13** None | Full reciprocity accounts for only **15.7%** of jurisdictions |
| **Mandatory E&O Insurance States** | **14 states** (27.5%) | `CO, IA, ID, KY, LA, MS, MT, ND, NE, NM, RI, SD, TN, WY` |

---

## Top 10 Most Burdensome & 5 Least Burdensome States (2026)

### Most Burdensome Jurisdictions (Ranks #1–#10)

| Rank | State | Burden Score | Cycle | Annualized Fee | 10-Yr State Fee | Annualized CE | Late Penalty | Grace Window |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| **1** | [North Dakota](https://agentrenewal.com/requirements/north-dakota-salesperson-renewal/) | **57.4** | 1 yr | $125 | $1,250 | 12.0 hrs/yr | $100 (80%) | 60 days |
| **2** | [Oregon](https://agentrenewal.com/requirements/oregon-broker-renewal/) | **52.8** | 2 yr | $150 | $1,500 | 15.0 hrs/yr | $150 (50%) | 365 days |
| **3** | [Nevada](https://agentrenewal.com/requirements/nevada-salesperson-renewal/) | **52.2** | 2 yr | $90 | $900 | 18.0 hrs/yr | $95 (53%) | 365 days |
| **4** | [New Mexico](https://agentrenewal.com/requirements/new-mexico-associate-broker-renewal/) | **50.5** | 3 yr | $90 | $900 | 12.0 hrs/yr | $540 (200%) | 365 days |
| **5** | [Louisiana](https://agentrenewal.com/requirements/louisiana-salesperson-renewal/) | **50.0** | 1 yr | $35 | $350 | 12.0 hrs/yr | $50 (143%) | 90 days |
| **6** | [Montana](https://agentrenewal.com/requirements/montana-salesperson-renewal/) | **47.9** | 1 yr | $80 | $800 | 12.0 hrs/yr | $80 (100%) | 730 days |
| **7** | [Connecticut](https://agentrenewal.com/requirements/connecticut-salesperson-renewal/) | **42.1** | 2 yr | $289 | $2,890 | 6.0 hrs/yr | $57 (10%) | 730 days |
| **8** | [New York](https://agentrenewal.com/requirements/new-york-salesperson-renewal/) | **41.3** | 2 yr | $32 | $325 | 11.2 hrs/yr | $200 (308%) | 730 days |
| **9** | [Arizona](https://agentrenewal.com/requirements/arizona-salesperson-renewal/) | **40.8** | 2 yr | $30 | $300 | 12.0 hrs/yr | $125 (208%) | 365 days |
| **10** | [West Virginia](https://agentrenewal.com/requirements/west-virginia-salesperson-renewal/) | **40.8** | 1 yr | $75 | $750 | 7.0 hrs/yr | $50 (67%) | 180 days |

### Least Burdensome Jurisdictions (Ranks #47–#51)

| Rank | State | Burden Score | Cycle | Annualized Fee | 10-Yr State Fee | Annualized CE | Late Penalty | Grace Window |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| **47** | [District of Columbia](https://agentrenewal.com/requirements/district-of-columbia-salesperson-renewal/) | **15.5** | 2 yr | $65 | $650 | 7.5 hrs/yr | $35 (27%) | 1,825 days |
| **48** | [Wisconsin](https://agentrenewal.com/requirements/wisconsin-salesperson-renewal/) | **15.5** | 2 yr | $30 | $300 | 9.0 hrs/yr | $25 (42%) | 1,825 days |
| **49** | [Pennsylvania](https://agentrenewal.com/requirements/pennsylvania-salesperson-renewal/) | **12.8** | 2 yr | $48 | $480 | 7.0 hrs/yr | $25 (26%) | 1,825 days |
| **50** | [Michigan](https://agentrenewal.com/requirements/michigan-salesperson-renewal/) | **11.5** | 3 yr | $26 | $260 | 6.0 hrs/yr | $20 (26%) | 1,095 days |
| **51** | [Georgia](https://agentrenewal.com/requirements/georgia-salesperson-renewal/) | **9.5** | 4 yr | $25 | $250 | 9.0 hrs/yr | $25 (25%) | 1,825 days |

---

## Methodology (Reproducible Scoring Formula)

Each jurisdiction's **Composite Burden Index Score** (`0` = lowest possible statutory burden, `100` = highest possible burden) is computed across **six min-max normalized factors** for standard ongoing entry-level licenses (Salesperson / Broker Associate, excluding one-time first-renewal Post-Licensing):

| Component | Weight | Direction | Formula |
|---|---:|---|---|
| **Annualized Renewal Fee** | **25%** | Higher = more burden | `cycle_renewal_fee_usd / cycle_years` |
| **Annualized CE Hours** | **25%** | Higher = more burden | `cycle_ce_hours / cycle_years` |
| **Renewal Cycle Frequency** | **15%** | Higher = more burden | `1 / cycle_years` (1-yr annual = max burden, 4-yr = min) |
| **Statutory Grace Period** | **15%** | **Reverse-scored** | Shorter grace/reinstatement window = higher burden |
| **Late Penalty (Dollars)** | **10%** | Higher = more burden | Initial statutory late fee in USD |
| **Late Penalty Share (%)** | **10%** | Higher = more burden | `(late_penalty_usd / cycle_renewal_fee_usd) * 100` |

Run `python scripts/compute_burden_index.py` to independently reproduce all 51 scores directly from `data/renewal_burden_index_2026.csv`. Full methodology and interactive state filters are published at [agentrenewal.com/burden-index/](https://agentrenewal.com/burden-index/).

---

## Repository Structure & Data Dictionary

```text
us-real-estate-licensing-dataset/
├── data/
│   ├── renewal_burden_index_2026.csv           # 51 rows × 20 columns (Burden Index & statutory fees/CE)
│   ├── reciprocity_matrix_2026.csv             # 51 rows × 19 columns (Flat reciprocity & E&O matrix)
│   └── reciprocity_matrix_2026.json            # 51 structured JSON objects with parsed partner arrays
├── scripts/
│   └── compute_burden_index.py                 # Reproducible 6-factor min-max scoring verification script
├── notebooks/
│   └── us_real_estate_licensing_eda_2026.ipynb # Starter EDA notebook (Kaggle & Jupyter ready)
├── assets/
│   └── burden_index_2026_chart.png             # Publication summary chart
├── CITATION.cff                                # Machine-readable academic/journalist citation metadata
├── dataset-metadata.json                       # Kaggle Datasets API manifest
└── LICENSE                                     # CC BY 4.0 International
```

### `data/renewal_burden_index_2026.csv` Schema

| Column | Type | Description |
|---|---|---|
| `rank` | int | National burden rank (`1` = most burdensome, `51` = least burdensome) |
| `state` / `state_abbr` | str | Full jurisdiction name and 2-letter USPS code (`DC` included) |
| `license_category` | str | Ongoing entry-level license tier analyzed (e.g., `Salesperson`, `Broker`, `Associate Broker`) |
| `burden_index_score` | float | 0–100 weighted composite statutory burden index |
| `cycle_years` | int | Statutory renewal cycle length in years (`1`, `2`, `3`, or `4`) |
| `cycle_renewal_fee_usd` | float | Standard on-time state board renewal fee per cycle (USD) |
| `annualized_fee_usd` | float | Normalized annual state fee (`cycle_renewal_fee_usd / cycle_years`) |
| `ten_year_fee_usd` | float | Standardized 10-year cumulative state licensing fee (USD) |
| `cycle_ce_hours` | float | Ongoing continuing education hours required per cycle |
| `annualized_ce_hours` | float | Normalized annual CE requirement (`cycle_ce_hours / cycle_years`) |
| `late_penalty_usd` | float | Initial statutory late renewal / reinstatement penalty (USD) |
| `late_penalty_share_pct` | float | Late penalty expressed as percentage of base renewal fee |
| `grace_period_days` | int | Statutory post-expiration reinstatement / grace window (days) |
| `mandatory_eo_insurance` | bool | Whether the jurisdiction mandates Errors & Omissions insurance by statute |
| `reciprocity_tier` | str | `Full`, `Mutual Recognition`, `Partial`, or `None` |
| `deadline_rule` | str | Statutory renewal cutoff rule (fixed statewide date vs. rolling birth/issue month) |
| `official_board_name` | str | Governing state real estate commission or regulatory agency |
| `official_source_url` | str | Primary government board URL |
| `agentrenewal_reference_url` | str | Detailed state statutory guide on AgentRenewal.com |

### `data/reciprocity_matrix_2026.csv` / `.json` Schema

Includes `state`, `state_abbr`, `reciprocity_status`, `participating_states` (semicolon-delimited in CSV, string array in JSON; `ALL` for Full Reciprocity), `participating_state_count`, `requirement_summary`, `statutory_notes`, `prelicensing_hours`, `application_exam_fee_usd`, `annual_board_fee_usd`, `two_year_renewal_fee_usd`, `annual_ce_hours`, `ce_cross_credit_policy`, `ce_cross_credit_notes`, `mandatory_eo_insurance`, `estimated_eo_annual_cost_usd`, `official_board_name`, `official_source_url`, and `agentrenewal_reference_url`.

---

## Python / Pandas Quickstart

```python
import pandas as pd

burden = pd.read_csv("data/renewal_burden_index_2026.csv", keep_default_na=False)
recip  = pd.read_csv("data/reciprocity_matrix_2026.csv", keep_default_na=False)

# Merge burden index with reciprocity & pre-licensing mandates
df = burden.merge(
    recip[["state_abbr", "prelicensing_hours", "application_exam_fee_usd", "ce_cross_credit_policy"]],
    on="state_abbr",
)

print("Top 5 most burdensome states:")
print(df[["rank", "state", "burden_index_score", "ten_year_fee_usd", "annualized_ce_hours"]].head(5))

print("\nMandatory E&O insurance states:", df[df["mandatory_eo_insurance"]]["state_abbr"].tolist())
```

---

## License & Citation

This dataset is released under the **Creative Commons Attribution 4.0 International License ([CC BY 4.0](LICENSE))**. You are free to share, adapt, visualize, and build commercial or academic projects using these files, provided you give appropriate credit with a link to **Agent Renewal Research Desk (`https://agentrenewal.com/burden-index/`)**.

### Suggested Citation (APA)
> Agent Renewal Research Desk. (2026). *U.S. 50-State Real Estate License Renewal Burden Index & Reciprocity Dataset (2026)* [Data set]. Agent Renewal / Kaggle. https://doi.org/10.34740/kaggle/dsv/23602717

### BibTeX
```bibtex
@dataset{agent_renewal_2026_burden_index,
  author       = {{Agent Renewal Research Desk}},
  title        = {{U.S. 50-State Real Estate License Renewal Burden Index \& Reciprocity Dataset (2026)}},
  year         = {2026},
  publisher    = {Agent Renewal / Kaggle},
  version      = {2026.1},
  doi          = {10.34740/kaggle/dsv/23602717},
  url          = {https://agentrenewal.com/burden-index/}
}
```
