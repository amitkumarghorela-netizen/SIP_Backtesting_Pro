"""
=========================================================
Adaptive SIP v2 – Value Averaging (Growth-Adjusted Path)
---------------------------------------------------------
The monthly target follows a future-value-of-annuity curve
compounding at VA_EXPECTED_ANNUAL_RETURN (~10% p.a. default):

    r       = (1 + annual_return)^(1/12) - 1
    target  = BASE_SIP * ((1+r)^t - 1) / r

If current portfolio value is below target, invest the
shortfall (capped at MAX_SIP). If above target, invest 0.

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
    VA_EXPECTED_ANNUAL_RETURN,
)
from strategies.base_strategy import BaseStrategy


class AdaptiveSIPV2Strategy(BaseStrategy):
    """
    Value Averaging with a growth-adjusted target path.
    """

    def __init__(self, portfolio):
        super().__init__(portfolio)
        self.period = 0
        # Monthly equivalent of the expected annual return
        self.monthly_rate = (1 + VA_EXPECTED_ANNUAL_RETURN) ** (1 / 12) - 1

    def reset(self):
        self.period = 0

    def _target(self, t: int) -> float:
        r = self.monthly_rate
        if r == 0:
            return t * BASE_SIP
        return BASE_SIP * ((1 + r) ** t - 1) / r

    def execute(self, row: pd.Series) -> Dict[str, Any]:

        price = float(row[PRICE_COLUMN])
        date = row["Date"]
        self.period += 1

        current_value = self.portfolio.total_units * price
        target = self._target(self.period)
        shortfall = target - current_value

        if shortfall > 0:
            investment = shortfall
            if USE_MAX_SIP:
                investment = min(investment, MAX_SIP)
            if MINIMUM_SIP is not None and investment < MINIMUM_SIP:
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
