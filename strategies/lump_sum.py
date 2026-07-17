"""
=========================================================
Lump Sum Strategy
---------------------------------------------------------
Invest the entire corpus on the very first trading day and
hold. Subsequent periods contribute nothing.

If LUMP_SUM_AMOUNT is None in config, the amount is
auto-calculated as N * BASE_SIP where N is the number of
first-trading-days the backtester will iterate over. To
support that, the strategy auto-detects the period count
on the first call from the backtester context.

Author  : Amit Kumar
Project : Professional Backtesting Framework
=========================================================
"""

from typing import Dict, Any
import pandas as pd

from config import BASE_SIP, LUMP_SUM_AMOUNT, PRICE_COLUMN
from strategies.base_strategy import BaseStrategy


class LumpSumStrategy(BaseStrategy):
    """
    All-in on day one.
    """

    def __init__(self, portfolio):
        super().__init__(portfolio)
        self.invested = False
        self.period = 0
        self.total_periods = None
        self.amount = LUMP_SUM_AMOUNT

    def reset(self):
        self.invested = False
        self.period = 0
        self.total_periods = None
        self.amount = LUMP_SUM_AMOUNT

    def execute(self, row: pd.Series) -> Dict[str, Any]:

        price = float(row[PRICE_COLUMN])
        date = row["Date"]
        self.period += 1

        # First period: invest the full lump sum
        if not self.invested:
            self.invested = True
            amount = self.amount
            if amount is None:
                # Auto: one year of monthly SIPs is a sensible default
                # unless backtester patches self.total_periods externally.
                n = self.total_periods if self.total_periods else 12
                amount = BASE_SIP * n
            units = self.portfolio.buy(date=date, price=price, amount=amount)
            signal = "LUMP_SUM"
            inv = amount
            bought = units
        else:
            inv = 0.0
            bought = 0.0
            signal = "HOLD"

        return {
            "Date": date,
            "Price": round(price, 2),
            "Signal": signal,
            "Target Value": "",
            "Portfolio Value": round(self.portfolio.total_units * price, 2),
            "Investment": round(inv, 2),
            "Units Bought": round(bought, 6),
        }
