import numpy as np


class Sharpe:

    @staticmethod
    def calculate(returns, risk_free=0.06):

        volatility = np.std(returns)

        if volatility == 0:
            return 0

        return (np.mean(returns) - risk_free / 252) / volatility * (252 ** 0.5)