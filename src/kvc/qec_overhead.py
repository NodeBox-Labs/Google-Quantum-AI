"""
Calculates the surface code overhead for a given logical error rate.
Benchmark II (DQI) uses the formula Score = R(eps) * Q^2 * T.
"""
import math

def compute_R(eps: float) -> float:
    """
    Computes the repetition factor R for a given physical error rate eps.
    Based on the Google Quantum AI paper's formulas.
    """
    # Assuming a standard surface code scaling
    # R ~ 1 / (eps_threshold - eps)^2
    eps_threshold = 0.01 # 1% threshold
    if eps >= eps_threshold:
        return float('inf')
    
    return 1.0 / ((eps_threshold - eps) ** 2)

def compute_total_cost(Q: int, T: int, eps: float) -> float:
    """Computes the full DQI score."""
    R = compute_R(eps)
    return R * (Q ** 2) * T

if __name__ == "__main__":
    print(f"Cost at 0.1% error: {compute_total_cost(100, 1000, 0.001)}")
    print(f"Cost at 0.5% error: {compute_total_cost(100, 1000, 0.005)}")
