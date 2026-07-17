"""
XIRR (Extended Internal Rate of Return) Helper
------------------------------------------------
Wrapper around pyxirr for calculating annualized returns
on irregular cashflow schedules.

Author  : Amit Kumar
Project : Professional Backtesting Framework
"""

from pyxirr import xirr


class XIRR:

    @staticmethod
    def calculate(dates, amounts):
        """
        Compute XIRR for a series of dated cashflows.

        Parameters
        ----------
        dates : list of datetime-like
            Transaction dates.
        amounts : list of float
            Cashflow amounts (negative = investment, positive = withdrawal/value).

        Returns
        -------
        float or 0.0
            Annualized rate of return, or 0.0 if calculation fails.
        """
        try:
            result = xirr(dates, amounts)
            if result is None:
                return 0.0
            return result
        except Exception:
            return 0.0
