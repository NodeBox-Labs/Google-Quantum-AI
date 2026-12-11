import numpy as np
class AmplitudeEstimation:
    def __init__(self, num_qubits: int):
        self.n = num_qubits
    def estimate(self, state: np.ndarray) -> float:
        return float(np.abs(state[0])**2)
