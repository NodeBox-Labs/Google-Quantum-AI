"""
Full Statevector simulator for verifying small kickmix circuits.
"""
import numpy as np

class StatevectorSimulator:
    def __init__(self, num_qubits: int):
        self.n = num_qubits
        self.state = np.zeros(2**num_qubits, dtype=complex)
        self.state[0] = 1.0 # |00...0>

    def apply_x(self, target: int):
        """Applies X gate."""
        mask = 1 << target
        for i in range(2**self.n):
            if (i & mask) == 0:
                j = i | mask
                self.state[i], self.state[j] = self.state[j], self.state[i]

    def apply_cx(self, control: int, target: int):
        """Applies CNOT gate."""
        mask_c = 1 << control
        mask_t = 1 << target
        for i in range(2**self.n):
            if (i & mask_c) != 0:
                if (i & mask_t) == 0:
                    j = i | mask_t
                    self.state[i], self.state[j] = self.state[j], self.state[i]

    def apply_z(self, target: int):
        """Applies Z gate."""
        mask = 1 << target
        for i in range(2**self.n):
            if (i & mask) != 0:
                self.state[i] *= -1

    def get_probabilities(self) -> np.ndarray:
        return np.abs(self.state)**2
