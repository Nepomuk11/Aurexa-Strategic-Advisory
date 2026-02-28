"""
etl_utils.py
------------
Data loading utilities for the Eldemark (EDX) case study.

Both sheets in Python_assignment_2026.xlsx have non-standard layouts:

  Company_data:
    - Rows 1–4 are metadata / blank
    - Row 5  = column headers
    - Row 6+ = data
    → load with header=4 (0-indexed)

  Shareholder_data:
    - Wide format: each company occupies a 4-column block separated by 1 gap column
    - Layout per block (0-indexed rows):
        row 4 = company ticker
        row 5 = company name
        row 6 = investor data column headers
        row 7+ = investor rows
    - First block starts at column index 2 (Excel col C)
    - Block stride = 5 (4 data cols + 1 gap col)
    → parse with header=None, loop over blocks, stack into long-format DataFrame
"""

from __future__ import annotations

import io
import logging

import pandas as pd

logger = logging.getLogger(__name__)

# ── Shareholder layout constants ───────────────────────────────────────────
_TICKER_ROW  = 4   # Excel row 5
_NAME_ROW    = 5   # Excel row 6
_HEADER_ROW  = 6   # Excel row 7  (investor column names)
_DATA_START  = 7   # Excel row 8  (first investor row)
_FIRST_COL   = 2   # Excel col C  (first data column)
_BLOCK_WIDTH = 4   # number of data columns per company block
_BLOCK_STRIDE = 5  # data cols + 1 gap col


def load_company_data(xlsx_bytes: io.BytesIO) -> pd.DataFrame:
    """Load the Company_data sheet into a tidy DataFrame.

    Skips the 4 metadata rows at the top; uses row 5 (index 4) as headers.
    """
    xlsx_bytes.seek(0)
    df = pd.read_excel(xlsx_bytes, sheet_name="Company_data", header=4)

    # Drop fully-empty columns that Excel sometimes appends
    df = df.dropna(axis=1, how="all")

    logger.info("Company_data loaded — %d rows × %d cols", *df.shape)
    return df


def load_shareholder_data(xlsx_bytes: io.BytesIO) -> pd.DataFrame:
    """Parse the wide-format Shareholder_data sheet into a long-format DataFrame.

    Each company's investor block is extracted and stacked vertically.
    The result has `Company_Ticker` and `Company_Name` prepended to the
    investor-level columns found in each block's header row.
    """
    xlsx_bytes.seek(0)
    raw = pd.read_excel(xlsx_bytes, sheet_name="Shareholder_data", header=None)

    n_cols  = raw.shape[1]
    frames  = []
    col     = _FIRST_COL
    n_companies = 0

    while col < n_cols:
        ticker = raw.iloc[_TICKER_ROW, col]

        # Stop when we run out of company blocks
        if pd.isna(ticker):
            break

        company_name  = raw.iloc[_NAME_ROW,   col]
        block_headers = raw.iloc[_HEADER_ROW, col : col + _BLOCK_WIDTH].tolist()

        # Investor data rows for this company
        block = raw.iloc[_DATA_START :, col : col + _BLOCK_WIDTH].copy()
        block.columns = block_headers
        block = block.dropna(how="all").reset_index(drop=True)

        block.insert(0, "Company_Ticker", ticker)
        block.insert(1, "Company_Name",   company_name)

        frames.append(block)
        n_companies += 1
        col += _BLOCK_STRIDE

    if not frames:
        raise ValueError(
            "No company blocks found in Shareholder_data. "
            "Check that the sheet layout matches the expected format."
        )

    result = pd.concat(frames, ignore_index=True)
    logger.info(
        "Shareholder_data loaded — %d companies, %d investor rows, %d cols",
        n_companies, len(result), result.shape[1],
    )
    return result
