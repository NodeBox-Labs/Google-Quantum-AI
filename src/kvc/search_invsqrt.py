"""Search for better precision parameters for the invsqrt reference circuit."""
import sys
import numpy as np
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[2] / "verifiers" / "invsqrt"))
from nr_reference_circuit import build_nr_circuit, Precision, relative_error

def main():
    n_p = 10
    max_x = 3 * (2**n_p - 2)**2
    np.random.seed(42)
    xs = np.random.randint(1, max_x, size=100_000)
    
    print(f"Searching precision parameters for n_p={n_p}...")
    print(f"{'delta':>5} | {'coef':>4} | {'sq':>2} | {'prod':>4} | {'res':>3} | {'Max Error':>9} | {'Toffolis':>8}")
    
    best_toffoli = float('inf')
    best_prec = None
    
    for delta_bits in [13, 14]:
        for coef_bits in [16, 17]:
            for square_bits in [26, 27, 28]:
                for product_bits in [26, 27, 28]:
                    for result_bits in [27, 28, 29]:
                        prec = Precision(delta_bits, coef_bits, square_bits, product_bits, result_bits)
                        try:
                            max_err = np.max(relative_error(n_p, prec, xs))
                            if max_err < 5.96e-8:
                                circuit = build_nr_circuit(n_p, prec=prec, compute_only=True)
                                toffolis = circuit.operation_statistics().num_toffoli_like
                                if toffolis < best_toffoli:
                                    best_toffoli = toffolis
                                    best_prec = prec
                                    print(f"{delta_bits:5d} | {coef_bits:4d} | {square_bits:2d} | {product_bits:4d} | {result_bits:3d} | {max_err:9.2e} | {toffolis:8d}  <-- BEST")
                        except Exception:
                            pass

    if best_prec:
        print(f"\nBest Precision: {best_prec}")
        circuit = build_nr_circuit(n_p, prec=best_prec)
        circuit.to_file("optimized_invsqrt.kmb", format="kmb")
        stats = circuit.operation_statistics()
        print(f"Saved optimized_invsqrt.kmb | Qubits: {circuit.num_qubits} | Toffolis: {stats.num_toffoli_like}")

if __name__ == "__main__":
    main()
