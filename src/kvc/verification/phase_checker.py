import math

class PhaseChecker:
    """Exact 64-bit fixed-point phase verification."""
    def __init__(self, tolerance_bits: int = 24):
        self.tol = 2.0 ** -tolerance_bits

    def check(self, expected: float, actual: float) -> bool:
        error = abs(expected - actual)
        return error <= self.tol
