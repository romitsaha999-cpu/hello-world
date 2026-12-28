class Math:
    """
    This replicates simple arithmetic functions: +,-,*,/
    """

    def __init__(self):
        pass

    def add(self, a: int, b: int):
        return a + b

    def sub(self, a: int, b: int):
        return a - b

    def mul(self, a: int, b: int):
        return a * b

    def div(self, a: int, b: int):
        try:
            return a / b
        except ZeroDivisionError:
            return "cannot divide because denominator is 0."