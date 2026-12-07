"""
Search for better precision parameters for the invsqrt reference circuit.
"""
import sys
import math
import numpy as np
from pathlib import Path

# Add verifiers to path
sys.path.append(str(Path(__file__).resolve().parents[2] / "verifiers" / "invsqrt"))
from nr_reference_circuit import build_nr_circuit, Precision, relative_error

def main():
    n_p = 10
    max_x = 3 * (2**n_p - 2)**2
    
    # Sample 100,000 random x values to quickly estimate worst-case error
    np.random.seed(42)
    xs = np.random.randint(1, max_x, size=100_000)
    
    print(f"Searching precision parameters for n_p={n_p}...")
    print(f"{'delta_bits':>10} | {'coef_bits':>9} | {'sq_bits':>7} | {'prod_bits':>9} | {'res_bits':>8} | {'Max Error':>12} | {'Toffolis':>10}")
    print("-" * 85)

    best_toffoli = float('inf')
    best_prec = None
    
    # Try systematically reducing the bits from the baseline (14, 17, 28, 28, 29)
    for delta_bits in [13, 14]:
        for coef_bits in [16, 17]:
            for square_bits in [26, 27, 28]:
                for product_bits in [26, 27, 28]:
                    for result_bits in [27, 28, 29]:
                        
                        prec = Precision(
                            delta_bits=delta_bits,
                            coef_bits=coef_bits,
                            square_bits=square_bits,
                            product_bits=product_bits,
                            result_bits=result_bits
                        )
                        
                        try:
                            # Check worst-case error on our sample
                            errs = relative_error(n_p, prec, xs)
                            max_err = np.max(errs)
                            
                            # The tolerance is 2^-24 = 5.96e-8
                            if max_err < 5.96e-8:
                                # Build the circuit to count Toffolis
                                circuit = build_nr_circuit(n_p, prec=prec, compute_only=True)
                                toffolis = circuit.operation_statistics().num_toffoli_like
                                
                                # If this is better than our baseline, print it
                                # Note: the circuit is built twice (compute + uncompute) in the real run
                                if toffolis < best_toffoli:
                                    best_toffoli = toffolis
                                    best_prec = prec
                                    print(f"{delta_bits:10d} | {coef_bits:9d} | {square_bits:7d} | {product_bits:9d} | {result_bits:8d} | {max_err:12.2e} | {toffolis:10d}  <-- NEW BEST")
                        except Exception as e:
                            pass # Skip overflows

    if best_prec:
        print(f"\nBest Precision found: {best_prec}")
        print(f"Toffolis per direction: {best_toffoli}")
        
        # Build the full circuit with the best precision and save it
        print("Building full optimized circuit...")
        circuit = build_nr_circuit(n_p, prec=best_prec)
        circuit.to_file("optimized_invsqrt.kmb", format="kmb")
        
        stats = circuit.operation_statistics()
        print(f"Saved optimized_invsqrt.kmb")
        print(f"Total Qubits: {circuit.num_qubits}")
        print(f"Total Toffolis: {stats.num_toffoli_like}")
        print(f"Total T-count: {stats.num_t_like}")

if __name__ == "__main__":
    main()
