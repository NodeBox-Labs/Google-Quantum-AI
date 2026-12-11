"""
Monte Carlo sampling for finding worst-case input errors.
"""
import numpy as np

def sample_worst_cases(precision, num_samples: int = 100_000, max_x: int = 3133452):
    """Samples random inputs to find the worst-case error."""
    xs = np.random.randint(1, max_x, size=num_samples)
    return xs
