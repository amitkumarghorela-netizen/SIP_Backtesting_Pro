import statistics


class Statistics:

    @staticmethod
    def average(data):

        return statistics.mean(data)

    @staticmethod
    def median(data):

        return statistics.median(data)

    @staticmethod
    def maximum(data):

        return max(data)

    @staticmethod
    def minimum(data):

        return min(data)