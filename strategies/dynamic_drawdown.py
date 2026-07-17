"""
=========================================================
Dynamic Drawdown SIP Strategy
---------------------------------------------------------
Strategy Rules

1. Base SIP is always mandatory.
2. High Water Mark (HWM) tracks the highest buy price.
3. Every completed drawdown slab increases SIP.
4. Investment = Base SIP + (Slabs × Step Increase)

Author  : Amit Kumar
Project : Professional Backtesting Framework
=========================================================
"""

import math
from typing import Dict, Any

import pandas as pd

from config import (
    BASE_SIP,
    STEP_INCREASE,
    DRAWDOWN_STEP,
    PRICE_COLUMN,
    USE_MAX_SIP,
    MAX_SIP
)

from strategies.base_strategy import BaseStrategy


class DynamicDrawdownStrategy(BaseStrategy):
    """
    Dynamic Drawdown SIP Strategy.
    """

    def __init__(self, portfolio):

        super().__init__(portfolio)

        self.hwm = None

    def reset(self):

        self.hwm = None

    def calculate_drawdown(self, price: float) -> float:

        if self.hwm is None:
            return 0.0

        return (self.hwm - price) / self.hwm

    def calculate_investment(self, drawdown: float) -> tuple[int, int]:

        slabs = math.floor(drawdown / (DRAWDOWN_STEP / 100))

        investment = BASE_SIP + (slabs * STEP_INCREASE)

        if USE_MAX_SIP:

            investment = min(investment, MAX_SIP)

        return investment, slabs

    def execute(self, row: pd.Series) -> Dict[str, Any]:

        price = float(row[PRICE_COLUMN])

        date = row["Date"]

        # First Buy
        if self.hwm is None:

            self.hwm = price

        # Update HWM
        if price > self.hwm:

            self.hwm = price

        # Drawdown
        drawdown = self.calculate_drawdown(price)

        # Investment
        investment, slabs = self.calculate_investment(drawdown)

        # Buy
        units = self.portfolio.buy(

            date=date,

            price=price,

            amount=investment

        )

        return {

            "Date": date,

            "Price": round(price, 2),

            "High Water Mark": round(self.hwm, 2),

            "Drawdown %": round(drawdown * 100, 2),

            "Slabs": slabs,

            "Investment": investment,

            "Units Bought": round(units, 6)

        }