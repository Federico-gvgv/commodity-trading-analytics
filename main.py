from pathlib import Path

from src.trades import load_trades

from src.market_data import (
    load_spot_prices,
    prepare_spot_prices,
    generate_forward_curves,
    generate_physical_differentials,
)

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"


def main() -> None:

    # Load trade data
    trades = load_trades(DATA_DIR / "trades.csv")

    # Load and prepare historical market data
    raw_prices = load_spot_prices(DATA_DIR / "spot_prices.csv")

    spot_prices, excluded_dates = prepare_spot_prices(raw_prices)

    # Ensure all trades fall on supported valuation dates
    valuation_dates = spot_prices["valuation_date"]

    invalid_trades = trades.loc[
        ~trades["trade_date"].isin(valuation_dates)
    ]

    if not invalid_trades.empty:
        raise ValueError(
            f"Trades found outside the valuation calendar: "
            f"{invalid_trades['trade_id'].tolist()}"
        )

    # Generate synthetic market data
    forward_curves = generate_forward_curves(spot_prices)

    differentials = generate_physical_differentials(spot_prices)

    # Save generated market data
    forward_curves.to_csv(
        DATA_DIR / "forward_curves.csv",
        index=False,
        float_format="%.2f",
    )

    differentials.to_csv(
        DATA_DIR / "physical_differentials.csv",
        index=False,
        float_format="%.2f",
    )

    # Display project summary
    print("CRUDE OIL TRADING ANALYTICS")
    print("=" * 60)

    print(f"\nNumber of trades: {len(trades)}")
    print(f"\nNumber of cargoes: {trades['cargo_id'].nunique()}")

    print("\nMARKET DATA SUMMARY")
    print("-" * 60)

    print(
        f"Valuation dates: "
        f"{spot_prices['valuation_date'].nunique()}"
    )

    print(f"Spot price observations: {len(spot_prices)}")
    print(f"Synthetic forward marks: {len(forward_curves)}")
    print(f"Synthetic basis marks: {len(differentials)}")

    print("\nEXCLUDED VALUATION DATES")
    print("-" * 60)

    if excluded_dates.empty:
        print("None")
    else:
        print(excluded_dates.to_string(index=False))

    # Display latest forward curves
    latest_date = forward_curves["valuation_date"].max()

    latest_curves = forward_curves.loc[
        forward_curves["valuation_date"] == latest_date
    ]

    curve_table = latest_curves.pivot(
        index="contract_month",
        columns="benchmark",
        values="price_usd_bbl",
    )

    print(f"\nFORWARD CURVES — {latest_date:%Y-%m-%d}")
    print("-" * 60)
    print(curve_table.to_string())

    print("\nMarket data files generated successfully.")


if __name__ == "__main__":
    main()
