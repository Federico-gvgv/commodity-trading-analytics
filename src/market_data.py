from pathlib import Path

import numpy as np
import pandas as pd


START_DATE = pd.Timestamp("2025-01-06")
END_DATE = pd.Timestamp("2025-02-14")

BENCHMARKS = ["BRENT", "WTI"]

CONTRACT_MONTHS = [
    "2025-04",
    "2025-05",
    "2025-06",
]

SERIES_IDS = {
    "BRENT": "DCOILBRENTEU",
    "WTI": "DCOILWTICO",
}

BENCHMARK_PHASES = {
    "BRENT": 0.0,
    "WTI": 1.0,
}

BASIS_PARAMETERS = {
    "NSEA_FOB": (-0.75, 0.0),
    "NWE_DELIVERED": (1.00, 1.0),
    "USGC_FOB": (0.85, 2.0),
}


def load_spot_prices(file_path: str | Path) -> pd.DataFrame:
    """Load historical EIA spot prices sourced from FRED."""

    prices = pd.read_csv(
        file_path,
        parse_dates=["valuation_date"],
        na_values=["."],
    )

    prices = prices.sort_values("valuation_date")

    prices = prices.loc[
        prices["valuation_date"].between(START_DATE, END_DATE)
    ].copy()

    if prices["valuation_date"].duplicated().any():
        raise ValueError("Duplicate spot price dates detected.")

    for benchmark in BENCHMARKS:
        prices[benchmark] = pd.to_numeric(
            prices[benchmark],
            errors="raise",
        )

    expected_dates = pd.bdate_range(START_DATE, END_DATE)

    missing_dates = expected_dates.difference(
        prices["valuation_date"]
    )

    if not missing_dates.empty:
        raise ValueError(
            f"Missing weekday rows: {missing_dates.tolist()}"
        )

    return prices.reset_index(drop=True)


def prepare_spot_prices(
    raw_prices: pd.DataFrame,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Select common valuation dates and convert prices to long format."""

    missing_mask = raw_prices[BENCHMARKS].isna().any(axis=1)

    excluded_dates = raw_prices.loc[missing_mask].copy()

    valid_prices = raw_prices.loc[~missing_mask].copy()

    spot_prices = valid_prices.melt(
        id_vars=["valuation_date"],
        value_vars=BENCHMARKS,
        var_name="benchmark",
        value_name="price_usd_bbl",
    )

    spot_prices["series_id"] = (
        spot_prices["benchmark"].map(SERIES_IDS)
    )

    spot_prices["source"] = "EIA via FRED"
    spot_prices["is_synthetic"] = False

    spot_prices = spot_prices.sort_values(
        ["valuation_date", "benchmark"]
    ).reset_index(drop=True)

    return spot_prices, excluded_dates


def generate_forward_curves(
    spot_prices: pd.DataFrame,
) -> pd.DataFrame:
    """Generate synthetic monthly forward prices anchored to spot."""

    base = spot_prices.copy()

    days = (
        base["valuation_date"] - START_DATE
    ).dt.days

    phase = base["benchmark"].map(BENCHMARK_PHASES)

    level_adjustment = (
        -0.50 + 0.25 * np.sin(days / 4 + phase)
    )

    curve_slope = (
        -0.45 + 0.65 * np.sin(days / 6 + phase)
    )

    curves = []

    for month_index, contract_month in enumerate(CONTRACT_MONTHS):

        curve = base[
            ["valuation_date", "benchmark"]
        ].copy()

        curve["contract_month"] = contract_month

        curve["spot_price_usd_bbl"] = base["price_usd_bbl"]

        adjustment = (
            level_adjustment + month_index * curve_slope
        )

        curve["price_usd_bbl"] = (
            curve["spot_price_usd_bbl"] + adjustment
        ).round(2)

        curve["term_adjustment_usd_bbl"] = (
            curve["price_usd_bbl"]
            - curve["spot_price_usd_bbl"]
        ).round(2)

        curve["source"] = "SYNTHETIC_SPOT_ANCHORED"
        curve["is_synthetic"] = True

        curves.append(curve)

    return (
        pd.concat(curves, ignore_index=True)
        .sort_values(
            ["valuation_date", "benchmark", "contract_month"]
        )
        .reset_index(drop=True)
    )


def generate_physical_differentials(
    spot_prices: pd.DataFrame,
) -> pd.DataFrame:
    """Generate hypothetical physical grade and location differentials."""

    dates = (
        spot_prices["valuation_date"]
        .drop_duplicates()
        .sort_values()
        .reset_index(drop=True)
    )

    days = (dates - START_DATE).dt.days

    differentials = []

    for basis_id, parameters in BASIS_PARAMETERS.items():

        base_differential, phase = parameters

        values = (
            base_differential
            + 0.20 * np.sin(days / 5 + phase)
        )

        basis = pd.DataFrame({
            "valuation_date": dates,
            "basis_id": basis_id,
            "differential_usd_bbl": values.round(2),
            "source": "SYNTHETIC",
            "is_synthetic": True,
        })

        differentials.append(basis)

    return (
        pd.concat(differentials, ignore_index=True)
        .sort_values(["valuation_date", "basis_id"])
        .reset_index(drop=True)
    )
