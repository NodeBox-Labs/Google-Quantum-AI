"""
Analyzes how depolarizing noise affects the phase kickback in the InvSqrt circuit.
"""
import numpy as np

def simulate_depolarizing_noise(num_qubits: int, num_gates: int, noise_prob: float) -> float:
    """
    Returns the estimated fidelity of the circuit under depolarizing noise.
    F ~ (1 - p)^N
    """
    return (1.0 - noise_prob) ** (num_qubits * num_gates)

def calculate_error_bound(noise_prob: float, tolerance: float):
    """Checks if noise pushes the circuit over the tolerance."""
    fidelity = simulate_depolarizing_noise(22, 7500, noise_prob)
    phase_error = np.sqrt(1 - fidelity)
    
    print(f"Noise Prob: {noise_prob:.4f} | Phase Error: {phase_error:.4e} | Tolerance: {tolerance:.4e}")
    return phase_error < tolerance

if __name__ == "__main__":
    calculate_error_bound(1e-5, 5.96e-8)
