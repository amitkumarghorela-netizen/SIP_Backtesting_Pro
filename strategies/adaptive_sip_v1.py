"""
=========================================================
Adaptive SIP v1 – Value Averaging (Linear Target Path)
---------------------------------------------------------
Each month, the portfolio has a target value that grows
linearly by BASE_SIP:

    target(t) = t * BASE_SIP      (t = 1, 2, 3, ...)

If the current portfolio value is below the target, invest
the shortfall. If it is at or above target, invest 0
(no selling / no withdrawal in this long-only SIP variant).

Investment is capped by MAX_SIP (if USE_MAX_SIP) and floored
by MINIMUM_SIP only when a positive contribution is made.

Author  : Amit Kumar
Project : Professional Backtesting Framework
=========================================================
"""

from typing import Dict, Any
import pandas as pd

from config import (
    BASE_SIP,
    MINIMUM_SIP,
    MAX_SIP,
    USE_MAX_SIP,
    PRICE_COLUMN,
)
from strategies.base_strategy import BaseStrategy


class AdaptiveSIPV1Strategy(BaseStrategy):
    """
    Value Averaging with a linear target path.
    """

    def __init__(self, portfolio):
        super().__init__(portfolio)
        self.period = 0

    def reset(self):
        self.period = 0

    def execute(self, row: pd.Series) -> Dict[str, Any]:

        price = float(row[PRICE_COLUMN])
        date = row["Date"]
        self.period += 1

        # Portfolio value BEFORE buying this month
        current_value = self.portfolio.total_units * price

        # Linear target: after t periods we want t * BASE_SIP
        target = self.period * BASE_SIP

        shortfall = target - current_value

        if shortfall > 0:
            investment = shortfall
            if USE_MAX_SIP:
                investment = min(investment, MAX_SIP)
            if MINIMUM_SIP is not None and investment < MINIMUM_SIP:
                # If the shortfall is smaller than MINIMUM_SIP, still buy
                # MINIMUM_SIP to keep at least one unit of flow going.
                investment = MINIMUM_SIP
            units = self.portfolio.buy(
                date=date, price=price, amount=investment
            )
            signal = "BUY_UNDER"
        else:
            investment = 0.0
            units = 0.0
            signal = "SKIP_ABOVE"

        new_value = self.portfolio.total_units * price

        return {
            "Date": date,
            "Price": round(price, 2),
            "Signal": signal,
            "Target Value": round(target, 2),
            "Portfolio Value": round(new_value, 2),
            "Investment": round(investment, 2),
            "Units Bought": round(units, 6),
        }
