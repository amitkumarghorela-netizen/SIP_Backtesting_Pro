"""
=========================================================
Historical Data Downloader
---------------------------------------------------------
Downloads OHLCV data from Yahoo Finance using yfinance.

Author  : Amit Kumar
Project : Professional Backtesting Framework
=========================================================
"""

import os
import time
from datetime import datetime

import pandas as pd
import yfinance as yf
from tqdm import tqdm

import config as _cfg
from config import (
    DATA_FOLDER,
    START_DATE,
    INTERVAL,
    RETRY_COUNT,
    AUTO_ADJUST,
)


# ==========================================
# CREATE DATA FOLDER
# ==========================================

os.makedirs(DATA_FOLDER, exist_ok=True)


# ==========================================
# DOWNLOAD FUNCTION
# ==========================================

def download_stock(ticker: str, force: bool = False):
    """
    Download historical data for a single ticker.

    If data already exists on disk and `force` is False,
    the download is skipped to save bandwidth and avoid
    trashing local data when the network is unavailable.
    """

    file_path = os.path.join(DATA_FOLDER, f"{ticker}.csv")

    # Skip download if file already exists (unless forced)
    if os.path.exists(file_path) and not force:
        print(f"⏭  {ticker} already exists (skipped). Use force=True to refresh.")
        return

    retries = RETRY_COUNT

    while retries > 0:

        try:

            end_date = (
                datetime.today().strftime("%Y-%m-%d")
            )

            df = yf.download(

                ticker,

                start=START_DATE,
                end=end_date,
                interval=INTERVAL,
                auto_adjust=AUTO_ADJUST,
                progress=False

            )

            if df.empty:

                print(f"❌ No Data : {ticker}")

                return

            if isinstance(df.columns, pd.MultiIndex):

                df.columns = df.columns.get_level_values(0)

            df.reset_index(inplace=True)

            df.to_csv(file_path, index=False)

            print(f"✅ {ticker} Saved")

            return

        except Exception as e:

            retries -= 1

            print(f"⚠ {ticker} Retry ({RETRY_COUNT - retries}/{RETRY_COUNT}) : {e}")

            if retries == 0:

                print(f"❌ Failed : {ticker}")
                print(e)

            time.sleep(2)


# ==========================================
# DOWNLOAD ALL
# ==========================================

def download_all(force: bool = False):

    print("=" * 60)

    print("Historical Data Downloader")

    print("=" * 60)

    for ticker in tqdm(_cfg.STOCKS):

        download_stock(ticker, force=force)

    print()

    print("=" * 60)

    print("Download Completed Successfully")

    print("=" * 60)


# ==========================================
# MAIN
# ==========================================

if __name__ == "__main__":

    import sys
    force = "--force" in sys.argv
    download_all(force=force)
