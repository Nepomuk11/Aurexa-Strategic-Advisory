"""
fx_utils.py
-----------
FX conversion utilities for the Eldemark (EDX) case study.
All financials are normalised to the base currency ESD.

Fixed rates (provided by the exercise brief):
    GBP → ESD : 1.432
    USD → ESD : 0.873
    AUD → ESD : 1.227
    INR → ESD : 1 / 100.3  (brief quotes ESD→INR = 100.3; inverted here)
    ESD → ESD : 1.0        (identity / pass-through)
"""

from __future__ import annotations

import pandas as pd


class FXConverter:
    """Convert financial values from various currencies into ESD.

    Usage
    -----
    >>> from fx_utils import fx_converter
    >>> fx_converter.to_esd(1_000, "GBP")
    1432.0
    >>> fx_converter.to_esd(series, "USD")   # also accepts a pd.Series
    """

    # Base rates: <source currency (upper)> → ESD
    _RATES: dict[str, float] = {
        "GBP": 1.432,
        "USD": 0.873,
        "AUD": 1.227,
        "INR": 1 / 100.3,  # ESD→INR = 100.3, so INR→ESD = 1/100.3
        "ESD": 1.0,
    }

    def to_esd(
        self,
        value: float | int | pd.Series,
        currency: str,
    ) -> float | pd.Series:
        """Convert *value* from *currency* to ESD.

        Parameters
        ----------
        value : scalar or pd.Series
            The financial figure(s) to convert.
        currency : str
            ISO-style currency code (case-insensitive).

        Returns
        -------
        float | pd.Series
            Value(s) expressed in ESD.

        Raises
        ------
        ValueError
            If *currency* is not in the supported rate table.
        """
        ccy = currency.strip().upper()
        if ccy not in self._RATES:
            supported = ", ".join(sorted(self._RATES))
            raise ValueError(
                f"Unsupported currency '{currency}'. "
                f"Supported currencies: {supported}"
            )
        return value * self._RATES[ccy]

    @property
    def supported_currencies(self) -> list[str]:
        """Return a sorted list of supported currency codes."""
        return sorted(self._RATES)


# Module-level singleton — import this directly for convenience.
fx_converter = FXConverter()


# ---------------------------------------------------------------------------
# Quick self-test (run: python fx_utils.py)
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    tests = [
        (1_000, "GBP", 1_432.0),
        (1_000, "USD", 873.0),
        (1_000, "AUD", 1_227.0),
        (1_000, "INR", 1_000 / 100.3),
        (1_000, "ESD", 1_000.0),
    ]
    print("FXConverter self-test")
    print("-" * 40)
    all_pass = True
    for value, ccy, expected in tests:
        result = fx_converter.to_esd(value, ccy)
        ok = abs(result - expected) < 1e-9
        status = "PASS" if ok else "FAIL"
        if not ok:
            all_pass = False
        print(f"  {value:,.0f} {ccy} → ESD  |  got {result:.6f}, expected {expected:.6f}  [{status}]")

    # Test unknown currency raises ValueError
    try:
        fx_converter.to_esd(100, "EUR")
        print("  Unknown currency test  [FAIL] — no exception raised")
        all_pass = False
    except ValueError as exc:
        print(f"  Unknown currency raises ValueError correctly  [PASS]")

    print("-" * 40)
    print("All tests passed." if all_pass else "SOME TESTS FAILED.")
