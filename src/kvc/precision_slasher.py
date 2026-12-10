"""
Aggressive precision reduction.
Searches for the absolute minimum number of bits required to pass the verifier tolerance.
"""
import sys
import numpy as np
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[2] / "verifiers" / "invsqrt"))
from nr_reference_circuit import Precision, relative_error

def find_minimum_precision(n_p: int, tolerance: float = 5.96e-8):
    """Finds the smallest precision that stays under the tolerance."""
    max_x = 3 * (2**n_p - 2)**2
    np.random.seed(42)
    xs = np.random.randint(1, max_x, size=100_000)
    
    best_prec = None
    min_toffolis = float('inf')
    
    # We aggressively reduce delta, coef, and square bits
    for delta in range(10, 15):
        for coef in range(12, 18):
            for sq in range(20, 28):
                try:
                    prec = Precision(delta, coef, sq, sq, sq)
                    max_err = np.max(relative_error(n_p, prec, xs))
                    if max_err < tolerance:
                        # If it passes, check the cost
                        # (Cost scales with sq bits)
                        if sq < min_toffolis:
                            min_toffolis = sq
                            best_prec = prec
                except Exception:
                    pass
    return best_prec
