import math
from fractions import Fraction
class InvSqrtNewtonRaphson:
    def __init__(self, precision_bits: int = 24):
        self.p = precision_bits
        self.tolerance = 2.0 ** -precision_bits
    def relative_error(self, x: int, y_approx: Fraction, beta: Fraction) -> float:
        y_exact = beta / math.sqrt(x)
        return abs(float(y_approx) - y_exact) / y_exact
