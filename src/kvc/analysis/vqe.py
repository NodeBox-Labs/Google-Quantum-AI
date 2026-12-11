import numpy as np
class VQE:
    def __init__(self, hamiltonian: np.ndarray):
        self.H = hamiltonian
    def energy(self, state: np.ndarray) -> float:
        return float(np.real(state.conj().T @ self.H @ state))
