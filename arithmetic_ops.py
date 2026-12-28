class Math:
    """
    This replicates simple arithmetic functions: +,-,*,/
    """

    def __init__(self, num: int):
        self.num = num

    def __add__(self, other: Math):
        return self.num + other.num

    def __sub__(self, other: Math):
        return self.num - other.num

    def __mul__(self, other: Math):
        return self.num * other.num

    def __truediv__(self, other: Math):
        try:
            return self.num / other.num
        except ZeroDivisionError:
            return "cannot divide because denominator is 0."

    def __floordiv__(self, other: Math):
            try:
                return self.num // other.num
            except ZeroDivisionError:
                return "cannot divide because denominator is 0."
