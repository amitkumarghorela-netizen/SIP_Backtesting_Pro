import numpy as np


class Volatility:

    @staticmethod
    def calculate(returns):

        return np.std(returns) * (252 ** 0.5)