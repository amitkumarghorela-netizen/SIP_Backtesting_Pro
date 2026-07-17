"""
=========================================================
Backtesting Engine
---------------------------------------------------------
Runs selected strategy on historical data.

Author  : Amit Kumar
Project : Professional Backtesting Framework
=========================================================
"""

import os

import pandas as pd

from config import (
    DATA_FOLDER,
    REPORT_FOLDER,
    PRICE_COLUMN,
    ACTIVE_STRATEGY
)

from portfolio import Portfolio
from strategy_manager import StrategyManager


class Backtester:

    def __init__(self, ticker: str):

        self.ticker = ticker

        self.file = os.path.join(
            DATA_FOLDER,
            f"{ticker}.csv"
        )

        if not os.path.exists(self.file):

            raise FileNotFoundError(
                f"Data file not found : {self.file}"
            )

        self.df = pd.read_csv(self.file)

        self.df["Date"] = pd.to_datetime(
            self.df["Date"]
        )

        self.df.sort_values(
            "Date",
            inplace=True
        )

        self.df.reset_index(
            drop=True,
            inplace=True
        )

        self.portfolio = Portfolio()

        self.strategy = StrategyManager.get_strategy(
            self.portfolio
        )

        # Pre-compute first-trading-day rows so strategies that need to know
        # total investment horizon (e.g. lump-sum auto mode) can use it.
        self._first_days = self.get_first_trading_days()

        # If strategy supports it, inform it about total periods
        if hasattr(self.strategy, "total_periods"):
            self.strategy.total_periods = len(self._first_days)

        self.report = []

    # ======================================================

    def get_first_trading_days(self):

        months = pd.date_range(

            start=self.df["Date"].min(),

            end=self.df["Date"].max(),

            freq="MS"

        )

        rows = []

        for month in months:

            month_data = self.df[
                self.df["Date"] >= month
            ]

            if month_data.empty:
                continue

            rows.append(month_data.iloc[0])

        return rows

    # ======================================================

    def run(self):

        for row in self._first_days:

            result = self.strategy.execute(row)

            result["Total Units"] = round(

                self.portfolio.total_units,

                6

            )

            result["Total Investment"] = round(

                self.portfolio.total_investment,

                2

            )

            self.report.append(result)

        last_price = float(

            self.df.iloc[-1][PRICE_COLUMN]

        )

        last_date = self.df.iloc[-1]["Date"]

        summary = self.portfolio.summary(

            last_date,

            last_price

        )

        print()

        print("=" * 60)

        print(self.ticker)

        print("=" * 60)

        print(f"Strategy        : {ACTIVE_STRATEGY}")

        print(f"Investment      : ₹{summary['Total Investment']:,.0f}")

        print(f"Units           : {summary['Total Units']:,.6f}")

        print(f"Average Price   : ₹{summary['Average Buy Price']:,.2f}")

        print(f"Portfolio Value : ₹{summary['Portfolio Value']:,.2f}")

        print(f"Profit          : ₹{summary['Profit']:,.2f}")

        print(f"XIRR            : {summary['XIRR']:.2f}%")

        report_df = pd.DataFrame(self.report)

        os.makedirs(

            REPORT_FOLDER,

            exist_ok=True

        )

        report_df.to_csv(

            os.path.join(

                REPORT_FOLDER,

                f"{self.ticker}_Report.csv"

            ),

            index=False

        )

        return {

            "Ticker": self.ticker,

            "Strategy": ACTIVE_STRATEGY,

            **summary

        }