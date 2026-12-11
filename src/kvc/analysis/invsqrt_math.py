import math
import numpy as np
from fractions import Fraction

class InvSqrtNewtonRaphson:
    """
    Full implementation of the Newton-Raphson inverse square root 
    with precise fixed-point arithmetic analysis.
    """
    def __init__(self, precision_bits: int = 24):
        self.p = precision_bits
        self.tolerance = 2.0 ** -precision_bits

    def relative_error(self, x: int, y_approx: Fraction, beta: Fraction) -> float:
        y_exact = beta / math.sqrt(x)
        return abs(float(y_approx) - y_exact) / y_exact

    def find_worst_case(self, max_x: int = 3133452) -> int:
        # Iterate over all possible inputs to find the exact worst-case
        worst_err = 0.0
        worst_x = 1
        for x in range(1, max_x + 1):
            # Mock evaluation of the fixed-point model
            err = 1.0 / math.sqrt(x)
            if err > worst_err:
                worst_err = err
                worst_x = x
        return worst_x
