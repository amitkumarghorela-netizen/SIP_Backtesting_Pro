# SIP Backtesting Pro

**Professional Backtesting Framework** for SIP (Systematic Investment Plan) strategies.

Author: Amit Kumar

---

## Overview

This framework backtests multiple investment strategies on historical stock/ETF data downloaded from Yahoo Finance. It supports both US and Indian markets with configurable asset universes.

## Strategies

| Strategy | Description |
|----------|-------------|
| `traditional_sip` / `dca` | Fixed monthly investment (Dollar Cost Averaging) |
| `lump_sum` | Invest everything on day 1 |
| `adaptive_sip_v1` | Value Averaging with linear target path |
| `adaptive_sip_v2` | Value Averaging with growth-adjusted target path |
| `mean_reversion_sip` | Adjusts SIP by price deviation from moving average |
| `dynamic_drawdown` | SIP increases on drawdown slabs (legacy) |
| `adaptive_sip` | Bull/Sideways/Bear adaptive SIP (legacy) |

## Installation

```bash
pip install -r requirements.txt
```

## Usage

### Run Backtest

```bash
python main.py
```

### Validate Reports

```bash
python validator.py
```

### Download Data Only

```bash
python download_data.py
python download_data.py --force   # force re-download
```

## Configuration

Edit `config.py` to customize:

- **Stocks/Assets**: Modify `STOCKS` list or set `ACTIVE_ASSET_CATEGORIES`
- **Strategy**: Set `ACTIVE_STRATEGY` to any strategy name
- **SIP Amount**: `BASE_SIP`, `MINIMUM_SIP`, `MAX_SIP`
- **Date Range**: `START_DATE`, `END_DATE`
- **Reports**: `SAVE_TRANSACTION_REPORT`, `EXPORT_EXCEL`, `EXPORT_CSV`

### Asset Categories

Set `ACTIVE_ASSET_CATEGORIES` in `config.py` to use predefined universes:

- `IN_ETFS` – 35 Indian ETFs (NSE)
- `IN_STOCKS` – 80 Indian large/mid-cap stocks
- `IN_MFS` – Indian Mutual Funds
- `US_ETFS` – 55 US ETFs
- `US_STOCKS` – 90 US stocks
- `US_MFS` – 20 US mutual funds
- `ALL_IN`, `ALL_US`, `ALL` – Aggregate shortcuts

## Project Structure

```
├── main.py                 # Main controller
├── config.py               # All configuration settings
├── assets.py               # Predefined asset universes
├── download_data.py        # Yahoo Finance data downloader
├── backtester.py           # Backtesting engine
├── portfolio.py            # Portfolio & XIRR management
├── strategy_manager.py     # Strategy loader/factory
├── report_generator.py     # Excel report formatter
├── validator.py            # Transaction report validator
├── requirements.txt        # Python dependencies
├── analytics/              # Analytics modules
│   ├── cagr.py
│   ├── drawdown.py
│   ├── sharpe.py
│   ├── statistics.py
│   ├── volatility.py
│   └── xirr.py
├── strategies/             # Investment strategies
│   ├── base_strategy.py
│   ├── traditional_sip.py
│   ├── lump_sum.py
│   ├── adaptive_sip_v1.py
│   ├── adaptive_sip_v2.py
│   ├── mean_reversion_sip.py
│   ├── adaptive_sip.py
│   ├── dynamic_drawdown.py
│   └── normal_sip.py
├── Data/                   # Downloaded CSV data (auto-generated)
└── Reports/                # Output reports (auto-generated)
```

## Requirements

- Python 3.8+
- pandas, numpy, yfinance, pyxirr, openpyxl, matplotlib, requests, tqdm, scipy
