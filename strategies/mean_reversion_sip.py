"""
=========================================================
Mean Reversion SIP
---------------------------------------------------------
Adjusts the monthly contribution based on how far price is
from its moving average.

    deviation = (MA - Price) / MA         (>0 when below MA)
    investment = BASE_SIP * (1 + sensitivity * deviation)

When price is below MA (cheap) we buy more; when above MA
(expensive) we buy less.

Investment is clipped to [MINIMUM_SIP, MAX_SIP] when those
settings are enabled.

Author  : Amit Kumar
Project : Professional Backtesting Framework
=========================================================
"""

from collections import deque
from typing import Dict, Any
import pandas as pd

from config import (
    BASE_SIP,
    MINIMUM_SIP,
    MAX_SIP,
    USE_MAX_SIP,
    PRICE_COLUMN,
    MR_MA_WINDOW,
    MR_SENSITIVITY,
)
from strategies.base_strategy import BaseStrategy


class MeanReversionSIPStrategy(BaseStrategy):
    """
    Moving-average based mean-reversion SIP.
    """

    def __init__(self, portfolio):
        super().__init__(portfolio)
        self.window = MR_MA_WINDOW
        self.sensitivity = MR_SENSITIVITY
        self.prices = deque(maxlen=self.window)

    def reset(self):
        self.prices = deque(maxlen=self.window)

    def execute(self, row: pd.Series) -> Dict[str, Any]:

        price = float(row[PRICE_COLUMN])
        date = row["Date"]

        # Push current price into window BEFORE computing MA
        # (current price is part of the series observed at decision time)
        self.prices.append(price)
        ma = sum(self.prices) / len(self.prices)

        if ma > 0:
            deviation = (ma - price) / ma
        else:
            deviation = 0.0

        investment = BASE_SIP * (1 + self.sensitivity * deviation)

        # Clipping
        if MINIMUM_SIP is not None:
            investment = max(investment, MINIMUM_SIP)
        if USE_MAX_SIP:
            investment = min(investment, MAX_SIP)
        if investment < 0:
            investment = 0.0

        units = self.portfolio.buy(date=date, price=price, amount=investment)

        if deviation > 0.02:
            signal = "BUY_MORE_BELOW_MA"
        elif deviation < -0.02:
            signal = "BUY_LESS_ABOVE_MA"
        else:
            signal = "NEUTRAL"

        new_value = self.portfolio.total_units * price

        return {
            "Date": date,
            "Price": round(price, 2),
            "Signal": signal,
            "MA": round(ma, 2),
            "Deviation %": round(deviation * 100, 2),
            "Portfolio Value": round(new_value, 2),
            "Investment": round(investment, 2),
            "Units Bought": round(units, 6),
        }
