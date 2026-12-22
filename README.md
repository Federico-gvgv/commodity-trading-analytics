# Crude Oil Trading: P&L and Exposure Analytics

A Python-based commercial analytics project simulating the operations of a physical crude oil trading desk.

## Project Overview

The project focuses on position management, pricing exposure, mark-to-market valuation, daily P&L attribution and commercial reporting for a portfolio of physical crude oil transactions and financial hedges.

The simulated portfolio consists of two commercial operations:

- A Brent-linked physical cargo purchase and resale, supported by futures hedges.
- A cross-benchmark physical trade involving WTI-linked purchases and Brent-linked sales.

## Planned Functionality

- Trade data management
- Position and exposure tracking
- Historical market data and forward curve modelling
- Mark-to-market valuation
- Daily and cumulative P&L
- P&L attribution and reconciliation
- Physical cargo economics
- Automated Excel reporting
- Data validation and calculation tests

## Technology

- Python
- Pandas
- NumPy
- SQLite
- Matplotlib
- Excel / XlsxWriter
- Pytest

## Installation

Clone the repository and install the dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python main.py
```

## Market Data

The historical valuation period covers 6 January to
14 February 2025.

Historical spot prices are sourced from the US Energy
Information Administration (EIA) through FRED:

- Brent: https://fred.stlouisfed.org/series/DCOILBRENTEU
- WTI: https://fred.stlouisfed.org/series/DCOILWTICO

All prices are denominated in USD per barrel.

The original spot price dataset preserves missing observations.
Dates without valid prices for both benchmarks are excluded
from the common portfolio valuation calendar.

## Forward Curve Modelling

Historical futures settlement prices are not included in the
current implementation.

Instead, synthetic forward curves are constructed for April,
May and June 2025 using historical spot price observations
and deterministic, time-varying level and slope adjustments.

The synthetic curves are designed to represent movements in
benchmark prices, calendar spreads and curve structure.

They are explicitly identified as simulated market data and
must not be interpreted as historical exchange settlements.

## Physical Pricing Differentials

Physical grade and location differentials are simulated
around hypothetical base values for:

- North Sea FOB crude
- Northwest Europe delivered crude
- US Gulf Coast FOB crude

Physical differentials are assumed to be constant across
contract months on each valuation date.

## Data and Assumptions

- Historical spot prices: observed market data.
- Forward curves: synthetic, anchored to historical spots.
- Physical differentials: synthetic.
- Trade executions and counterparties: simulated.
- Currency: USD.
- Quantity unit: barrels.
- Valuation frequency: common market observation dates.

The historical replay uses published observations rather than
point-in-time data availability or intraday trading information.
It is not a trading strategy backtest.

## Development Status

- [x] Project initialization
- [x] Simulated trade blotter
- [x] Historical market data
- [x] Synthetic forward curves
- [x] Synthetic physical differentials
- [ ] Database and data validation
- [ ] Position and exposure analytics
- [ ] Mark-to-market and P&L
- [ ] P&L attribution and reconciliation
- [ ] Commercial reporting
- [ ] Automated calculation tests