import numpy as np
class QFT:
    def __init__(self, n: int):
        self.n = n
    def matrix(self) -> np.ndarray:
        return np.fft.fft(np.eye(2**self.n)) / np.sqrt(2**self.n)
