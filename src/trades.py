from pathlib import Path

import pandas as pd


def load_trades(file_path: str | Path) -> pd.DataFrame:
    """Load the trade blotter and calculate signed trade quantities."""

    trades = pd.read_csv(
        file_path,
        parse_dates=["trade_date", "delivery_date"],
        dtype={"contract_month": "string"},
    )

    side_mapping = {
        "BUY": 1,
        "SELL": -1,
    }

    trades["signed_quantity_bbl"] = (
        trades["quantity_bbl"] * trades["side"].map(side_mapping)
    )

    return trades
