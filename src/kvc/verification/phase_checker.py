class PhaseChecker:
    def __init__(self, tol_bits: int = 24):
        self.tol = 2.0 ** -tol_bits
    def check(self, expected: float, actual: float) -> bool:
        return abs(expected - actual) <= self.tol
