"""
=========================================================
Portfolio Management Module
---------------------------------------------------------
Handles

- Buy Transactions
- Cashflows
- Holdings
- Portfolio Value
- Profit
- XIRR

Author  : Amit Kumar
Project : Professional Backtesting Framework
=========================================================
"""

from typing import List, Dict

import pandas as pd
from pyxirr import xirr


class Portfolio:

    def __init__(self):

        self.total_units = 0.0

        self.total_investment = 0.0

        self.cashflows = []

        self.transactions: List[Dict] = []

    # --------------------------------------------------

    def buy(self, date, price, amount):

        units = amount / price

        self.total_units += units

        self.total_investment += amount

        self.cashflows.append(
            (
                date,
                -amount
            )
        )

        self.transactions.append({

            "Date": date,

            "Price": round(price, 2),

            "Investment": amount,

            "Units": round(units, 6),

            "Total Units": round(self.total_units, 6)

        })

        return units

    # --------------------------------------------------

    def portfolio_value(self, last_price):

        return self.total_units * last_price

    # --------------------------------------------------

    def profit(self, last_price):

        return self.portfolio_value(last_price) - self.total_investment

    # --------------------------------------------------

    def average_buy_price(self):

        if self.total_units == 0:

            return 0

        return self.total_investment / self.total_units

    # --------------------------------------------------

    def calculate_xirr(self, last_date, last_price):

        cashflows = self.cashflows.copy()

        cashflows.append(

            (

                last_date,

                self.portfolio_value(last_price)

            )

        )

        dates = [i[0] for i in cashflows]

        amounts = [i[1] for i in cashflows]

        try:
            result = xirr(dates, amounts)
            if result is None:
                return 0.0
            return result
        except Exception:
            return 0.0

    # --------------------------------------------------

    def transaction_history(self):

        return pd.DataFrame(self.transactions)

    # --------------------------------------------------

    def summary(self, last_date, last_price):

        return {

            "Total Investment": round(self.total_investment, 2),

            "Total Units": round(self.total_units, 6),

            "Average Buy Price": round(self.average_buy_price(), 2),

            "Current Price": round(last_price, 2),

            "Portfolio Value": round(

                self.portfolio_value(last_price), 2

            ),

            "Profit": round(

                self.profit(last_price), 2

            ),

            "XIRR": round(

                self.calculate_xirr(

                    last_date,

                    last_price

                ) * 100,

                2

            )

        }