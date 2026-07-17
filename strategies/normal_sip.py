"""
=========================================================
Normal SIP Strategy
---------------------------------------------------------
Invest a fixed SIP amount every month on the
first trading day.

Author  : Amit Kumar
Project : Professional Backtesting Framework
=========================================================
"""

from typing import Dict, Any

import pandas as pd

from config import (
    BASE_SIP,
    PRICE_COLUMN
)

from strategies.base_strategy import BaseStrategy


class NormalSIPStrategy(BaseStrategy):
    """
    Fixed Monthly SIP Strategy.
    """

    def __init__(self, portfolio):

        super().__init__(portfolio)

    def reset(self):
        """
        Reset strategy state.
        """
        pass

    def execute(self, row: pd.Series) -> Dict[str, Any]:

        price = float(row[PRICE_COLUMN])

        date = row["Date"]

        units = self.portfolio.buy(

            date=date,

            price=price,

            amount=BASE_SIP

        )

        return {

            "Date": date,

            "Price": round(price, 2),

            "High Water Mark": "",

            "Drawdown %": "",

            "Slabs": "",

            "Investment": BASE_SIP,

            "Units Bought": round(units, 6)

        }

    def __str__(self):

        return self.name