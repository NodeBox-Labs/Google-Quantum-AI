import numpy as np
class DensityMatrix:
    def __init__(self, n: int):
        self.rho = np.zeros((2**n, 2**n))
    def trace(self) -> float:
        return float(np.trace(self.rho))
