"""
=========================================================
Base Strategy
---------------------------------------------------------
All investment strategies inherit from this class.

Author  : Amit Kumar
Project : Professional Backtesting Framework
=========================================================
"""

from abc import ABC, abstractmethod
from typing import Any

import pandas as pd


class BaseStrategy(ABC):
    """
    Base class for all SIP strategies.
    """

    def __init__(self, portfolio: Any):
        """
        Initialize strategy.

        Parameters
        ----------
        portfolio : Portfolio
            Portfolio object used for recording transactions.
        """

        self.portfolio = portfolio

        self.name = self.__class__.__name__

    @abstractmethod
    def execute(self, data: pd.DataFrame) -> None:
        """
        Execute strategy.

        Parameters
        ----------
        data : pandas.DataFrame
            Historical stock data.
        """
        pass

    def reset(self):
        """
        Reset strategy state.

        Child strategies can override if required.
        """
        pass

    def __str__(self):

        return self.name

    def __repr__(self):

        return self.name