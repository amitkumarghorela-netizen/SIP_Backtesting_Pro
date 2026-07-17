"""
=========================================================
Adaptive SIP Strategy
---------------------------------------------------------
Strategy Rules

1. Base SIP is always invested.
2. Tracks High Water Mark (HWM) of price.
3. Bull Market (new highs / low drawdown):
   - Reduces SIP by REDUCTION_FACTOR (avoids buying expensive).
4. Sideways Market (small drawdown):
   - Invests BASE_SIP.
5. Bear Market (drawdown beyond DRAWDOWN_STEP):
   - Adds STEP_INCREASE for every slab of drawdown.
   - Can be capped at MAX_SIP (when USE_MAX_SIP is True).
6. Minimum SIP is respected when MINIMUM_SIP is set.

Author  : Amit Kumar
Project : Professional Backtesting Framework
=========================================================
"""

import math
from typing import Dict, Any

import pandas as pd

from config import (
    BASE_SIP,
    MINIMUM_SIP,
    STEP_INCREASE,
    DRAWDOWN_STEP,
    REDUCTION_FACTOR,
    PRICE_COLUMN,
    USE_MAX_SIP,
    MAX_SIP,
    ENABLE_BULL_MODE,
    ENABLE_SIDEWAYS_MODE,
    ENABLE_BEAR_MODE,
    USE_HIGH_WATER_MARK,
)

from strategies.base_strategy import BaseStrategy


class AdaptiveSIPStrategy(BaseStrategy):
    """
    Adaptive SIP Strategy (Bull / Sideways / Bear).
    """

    # Regime labels
    BULL = "BULL"
    SIDEWAYS = "SIDEWAYS"
    BEAR = "BEAR"

    def __init__(self, portfolio):

        super().__init__(portfolio)

        self.hwm = None

    def reset(self):

        self.hwm = None

    # ------------------------------------------------------

    def calculate_drawdown(self, price: float) -> float:

        if self.hwm is None or self.hwm == 0:
            return 0.0

        return (self.hwm - price) / self.hwm

    # ------------------------------------------------------

    def _bull_investment(self) -> float:
        """Invest reduced amount in bull market (at/near new highs)."""
        if ENABLE_BULL_MODE:
            return BASE_SIP * REDUCTION_FACTOR
        return BASE_SIP

    def _sideways_investment(self) -> float:
        """Invest base SIP in sideways market."""
        if ENABLE_SIDEWAYS_MODE:
            return BASE_SIP
        return BASE_SIP

    def _bear_investment(self, slabs: int) -> float:
        """Invest more when drawdown deepens."""
        if ENABLE_BEAR_MODE:
            return BASE_SIP + (slabs * STEP_INCREASE)
        return BASE_SIP

    # ------------------------------------------------------

    def calculate_investment(self, drawdown: float):
        """
        Decide SIP amount based on drawdown regime.

        Returns (investment, slabs, regime).
        """

        # Drawdown slab size (percentage points -> fraction)
        slab_size = DRAWDOWN_STEP / 100.0

        # No drawdown or tiny drawdown -> Bull regime
        if drawdown < slab_size:
            regime = self.BULL if ENABLE_BULL_MODE else self.SIDEWAYS
            if regime == self.BULL:
                investment = self._bull_investment()
            else:
                investment = self._sideways_investment()
            slabs = 0
        else:
            slabs = math.floor(drawdown / slab_size)
            # If exactly 1 slab but we want sideways for mild drawdown,
            # treat as bear only if BEAR mode is enabled.
            if ENABLE_BEAR_MODE and slabs >= 1:
                regime = self.BEAR
                investment = self._bear_investment(slabs)
            else:
                regime = self.SIDEWAYS
                investment = self._sideways_investment()

        # Cap at maximum SIP
        if USE_MAX_SIP:
            investment = min(investment, MAX_SIP)

        # Floor at minimum SIP
        if MINIMUM_SIP is not None:
            investment = max(investment, MINIMUM_SIP)

        return investment, slabs, regime

    # ------------------------------------------------------

    def execute(self, row: pd.Series) -> Dict[str, Any]:

        price = float(row[PRICE_COLUMN])
        date = row["Date"]

        # First buy: initialize HWM
        if self.hwm is None:
            self.hwm = price

        # Update HWM when price makes new high
        if USE_HIGH_WATER_MARK and price > self.hwm:
            self.hwm = price

        drawdown = self.calculate_drawdown(price)

        investment, slabs, regime = self.calculate_investment(drawdown)

        units = self.portfolio.buy(
            date=date,
            price=price,
            amount=investment,
        )

        return {
            "Date": date,
            "Price": round(price, 2),
            "High Water Mark": round(self.hwm, 2) if self.hwm is not None else "",
            "Drawdown %": round(drawdown * 100, 2),
            "Slabs": slabs,
            "Regime": regime,
            "Investment": round(investment, 2),
            "Units Bought": round(units, 6),
        }
