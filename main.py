from pathlib import Path

from src.trades import load_trades


BASE_DIR = Path(__file__).resolve().parent
TRADE_FILE = BASE_DIR  / "data" / "trades.csv"


def main() -> None:
    trades = load_trades(TRADE_FILE)

    display_columns = [
        "trade_id",
        "trade_date",
        "cargo_id",
        "instrument_type",
        "benchmark",
        "side",
        "signed_quantity_bbl",
        "execution_price",
        "contract_month",
    ]

    print("CRUDE OIL TRADING ANALYTICS")
    print("=" * 60)

    print(f"\nNumber of trades: {len(trades)}")
    print(f"\nNumber of cargoes: {trades['cargo_id'].nunique()}")

    print("\nTRADE BLOTTER\n")
    print(trades[display_columns].to_string(index=False))


if __name__ == "__main__":
    main()
