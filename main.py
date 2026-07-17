"""
=========================================================
Professional Backtesting Framework

Main Controller

Author  : Amit Kumar
=========================================================
"""

import os
import sys
import pandas as pd

from config import (
    STOCKS,
    REPORT_FOLDER,
    ACTIVE_ASSET_CATEGORIES,
)

from assets import get_tickers
from backtester import Backtester
from report_generator import format_summary


def resolve_tickers():
    """Decide which tickers to run this session."""
    if ACTIVE_ASSET_CATEGORIES:
        tickers = get_tickers(ACTIVE_ASSET_CATEGORIES)
    else:
        tickers = list(STOCKS)

    # Remove duplicates while preserving order
    seen = set()
    uniq = []
    for t in tickers:
        if t not in seen:
            seen.add(t)
            uniq.append(t)
    return uniq


def main():

    print("\n")
    print("=" * 70)
    print(" PROFESSIONAL BACKTESTING FRAMEWORK ")
    print("=" * 70)

    tickers = resolve_tickers()

    print(f" Asset Categories : {ACTIVE_ASSET_CATEGORIES or '(legacy STOCKS list)'}")
    print(f" Total Tickers    : {len(tickers)}")
    print("=" * 70)

    # ---------------------------------
    # Step-1 Download latest data
    # ---------------------------------

    # Lazy-import so we can patch config.STOCKS first and download_all()
    # sees the new universe via its `from config import *` binding.
    import config as _cfg
    _cfg.STOCKS = tickers

    from download_data import download_all
    download_all()

    # ---------------------------------
    # Step-2 Run Backtest
    # ---------------------------------

    summary = []

    print("\n")
    print("=" * 70)
    print(" RUNNING BACKTEST ")
    print("=" * 70)

    for ticker in tickers:

        try:

            bt = Backtester(ticker)

            result = bt.run()

            summary.append(result)

        except Exception as e:

            print(f"{ticker} : {e}")

    # ---------------------------------
    # Step-3 Create Summary Report
    # ---------------------------------

    if len(summary):

        os.makedirs(REPORT_FOLDER, exist_ok=True)

        summary_df = pd.DataFrame(summary)

        summary_file = os.path.join(
            REPORT_FOLDER,
            "Summary.xlsx"
        )

        summary_df.to_excel(
            summary_file,
            index=False
        )

        format_summary(summary_file)

        print("\n")
        print("=" * 70)
        print(" SUMMARY REPORT CREATED ")
        print("=" * 70)

        print(summary_df)

    print("\n")
    print("=" * 70)
    print(" BACKTEST COMPLETED SUCCESSFULLY ")
    print("=" * 70)


if __name__ == "__main__":

    main()