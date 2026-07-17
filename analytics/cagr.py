class CAGR:

    @staticmethod
    def calculate(start_value, end_value, years):

        if start_value <= 0:
            return 0

        return (end_value / start_value) ** (1 / years) - 1