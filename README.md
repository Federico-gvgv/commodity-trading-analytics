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

## Data and Assumptions

All physical transactions, futures trades, execution prices and commercial cargo information are simulated.

Historical Brent and WTI spot price observations will be obtained from publicly available sources. Synthetic forward curves will be explicitly identified as simulated data and will not be represented as actual exchange settlements prices.

The project is intended for educational and portfolio demonstration purposes.