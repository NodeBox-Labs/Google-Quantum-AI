import numpy as np
class StatevectorSim:
    def __init__(self, n: int):
        self.state = np.zeros(2**n)
        self.state[0] = 1.0
    def apply_x(self, q: int):
        pass
