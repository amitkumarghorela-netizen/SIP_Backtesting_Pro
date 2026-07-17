class Drawdown:

    @staticmethod
    def calculate(values):

        peak = values[0]

        max_drawdown = 0

        for value in values:

            if value > peak:
                peak = value

            drawdown = (peak - value) / peak

            if drawdown > max_drawdown:
                max_drawdown = drawdown

        return max_drawdown