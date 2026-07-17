"""
=========================================================
Traditional SIP Strategy
---------------------------------------------------------
Invest a fixed BASE_SIP amount every month on the first
trading day, regardless of market conditions.
(Alias: DCA — Dollar Cost Averaging.)

Author  : Amit Kumar
Project : Professional Backtesting Framework
=========================================================
"""

from typing import Dict, Any
import pandas as pd

from config import BASE_SIP, PRICE_COLUMN
from strategies.base_strategy import BaseStrategy


class TraditionalSIPStrategy(BaseStrategy):
    """
    Fixed Monthly SIP (a.k.a Dollar Cost Averaging).
    """

    def __init__(self, portfolio):
        super().__init__(portfolio)

    def execute(self, row: pd.Series) -> Dict[str, Any]:

        price = float(row[PRICE_COLUMN])
        date = row["Date"]

        units = self.portfolio.buy(
            date=date,
            price=price,
            amount=BASE_SIP,
        )

        return {
            "Date": date,
            "Price": round(price, 2),
            "Signal": "FIXED_SIP",
            "Target Value": "",
            "Portfolio Value": round(self.portfolio.total_units * price, 2),
            "Investment": BASE_SIP,
            "Units Bought": round(units, 6),
        }
