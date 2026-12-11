"""
Simulation of the Rotated Surface Code.
Used to compute the repetition factor R(epsilon) for the DQI benchmark.
"""
import numpy as np

class RotatedSurfaceCode:
    def __init__(self, distance: int, error_rate: float):
        self.d = distance
        self.p = error_rate

    def generate_errors(self, shots: int) -> np.ndarray:
        """Generates random X and Z errors on data qubits."""
        num_data = self.d ** 2
        return np.random.rand(shots, num_data) < self.p

    def extract_syndromes(self, errors: np.ndarray) -> np.ndarray:
        """
        Extracts X and Z stabilizer syndromes.
        (Simplified 2D lattice model).
        """
        shots, num_data = errors.shape
        # In a real surface code, syndromes are parity checks of adjacent data qubits
        num_syndromes = (self.d ** 2) - 1
        syndromes = np.zeros((shots, num_syndromes), dtype=bool)
        
        # Mock syndrome extraction (parity of adjacent qubits)
        for i in range(num_syndromes):
            syndromes[:, i] = errors[:, i % num_data] ^ errors[:, (i + 1) % num_data]
        return syndromes

    def decode_mwpm(self, syndromes: np.ndarray) -> np.ndarray:
        """
        Minimum-Weight Perfect Matching (MWPM) decoder.
        (Mock implementation using greedy matching).
        """
        shots = syndromes.shape[0]
        corrections = np.zeros((shots, self.d ** 2), dtype=bool)
        for i in range(shots):
            # Simplified: flip qubits based on syndrome density
            if np.sum(syndromes[i]) > 0:
                corrections[i, 0] = True
        return corrections

    def calculate_logical_error_rate(self, shots: int = 10000) -> float:
        errors = self.generate_errors(shots)
        syndromes = self.extract_syndromes(errors)
        corrections = self.decode_mwpm(syndromes)
        
        # Check logical parity
        logical_errors = 0
        for i in range(shots):
            residual = errors[i] ^ corrections[i]
            if np.sum(residual) % 2 != 0:
                logical_errors += 1
        return logical_errors / shots

    def compute_repetition_factor(self) -> float:
        """Computes R(epsilon) based on the logical error rate."""
        eps_L = self.calculate_logical_error_rate(1000)
        if eps_L == 0:
            return 1.0
        return 1.0 / eps_L

if __name__ == "__main__":
    code = RotatedSurfaceCode(distance=3, error_rate=0.001)
    R = code.compute_repetition_factor()
    print(f"Repetition factor R(eps): {R:.2f}")
