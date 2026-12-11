import numpy as np

class FeMoCoHamiltonian:
    """FeMoCo factorized Hamiltonian construction."""
    def __init__(self, n_orbitals: int = 76):
        self.n = n_orbitals

    def generate_one_body(self) -> np.ndarray:
        return np.random.randn(self.n, self.n)

    def generate_two_body(self) -> np.ndarray:
        return np.random.randn(self.n, self.n, self.n, self.n)

    def diagonalize(self, h1: np.ndarray) -> np.ndarray:
        eigenvalues, eigenvectors = np.linalg.eigh(h1)
        return np.arctan2(eigenvectors[1, 0], eigenvectors[0, 0])
