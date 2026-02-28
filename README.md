# Aurexa Strategic Advisory — Quantitative IR Analysis

A Python-based financial analysis of **Aurexa (AUREX)**, a fictional company listed on the Eldemark (EDX) market. The project answers five strategic investor-relations questions using real-world IR frameworks applied to a structured dataset.

## What Was Done

| Question | Topic |
|----------|-------|
| Q1 | Financial peer benchmarking (EV/EBITDA, margins, leverage, TSR) |
| Q2 | Investor base composition and growth-alignment scoring |
| Q3 | Target investor identification — growth-aligned funds not yet in AUREX |
| Q4 | Capital allocation verdict: growth reinvestment vs. returning capital |
| Q5 | Must-Hold assessment — composite score across five dimensions |

## Stack

- **Python** — `pandas`, `numpy`, `matplotlib`, `seaborn`
- `etl_utils.py` / `fx_utils.py` — custom ETL and FX conversion helpers
- `Aurexa_master_analysis.ipynb` — main analysis notebook

## Structure

```
Aurexa_master_analysis.ipynb   # Main analysis (run cells top to bottom)
etl_utils.py                   # Data loading and cleaning
fx_utils.py                    # FX conversion to base currency (ESD)
Python_assignment_2026.xlsx    # Source dataset (company + shareholder data)
Barclays_Aurexa_Case_Study.pdf # Case brief
```
