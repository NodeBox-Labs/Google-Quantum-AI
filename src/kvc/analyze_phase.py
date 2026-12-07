"""
Analyze how many bits of the output y1 are actually needed to meet the 2^-24 error bound.
"""
import sys
import numpy as np
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[2] / "verifiers" / "invsqrt"))
from nr_reference_circuit import Precision, fixed_point_model

def main():
    n_p = 10
    max_x = 3 * (2**n_p - 2)**2
    # Use our new optimized precision
    prec = Precision(delta_bits=13, coef_bits=17, square_bits=27, product_bits=27, result_bits=27)
    
    np.random.seed(42)
    xs = np.random.randint(1, max_x, size=100_000)
    
    # Get the full fixed-point output of our circuit
    y1 = fixed_point_model(n_p, prec, xs)
    out_bits = prec.output_bits(n_p)
    
    exact = 1 / np.sqrt(xs.astype(np.float64))
    
    print(f"Testing phase precision with {out_bits} total bits.")
    print(f"{'Dropped Bits':>12} | {'Max Phase Error (turns)':>22} | {'Tolerance (2^-24)':>18}")
    print("-" * 60)
    
    for drop in range(0, 5):
        # Zero out the lowest 'drop' bits of y1
        y1_trunc = (y1 >> drop) << drop
        
        # Approximate inverse square root
        approx = y1_trunc / 2.0**out_bits
        
        # The phase error is |approx - exact| (since beta=1)
        max_err = np.max(np.abs(approx - exact))
        
        print(f"{drop:12d} | {max_err:22.2e} | {5.96e-8:18.2e}")

if __name__ == "__main__":
    main()
