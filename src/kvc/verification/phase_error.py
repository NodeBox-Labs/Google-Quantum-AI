"""
Calculates the exact phase error of a kickmix circuit.
"""
import numpy as np

def compute_phase_error(expected_phase: float, actual_phase: float) -> float:
    """Computes the absolute error between expected and actual phase."""
    return abs(expected_phase - actual_phase)
