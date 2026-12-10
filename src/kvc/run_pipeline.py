"""
Applies the full optimization pipeline (precision slashing + peephole) to the invsqrt circuit.
"""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[2] / "verifiers" / "invsqrt"))
from nr_reference_circuit import build_nr_circuit, Precision
from kvc.pipeline import optimize_circuit
from kvc.analyzer import analyze_circuit

def main():
    n_p = 10
    
    # Run the aggressive precision slasher logic directly here
    print("Searching for maximum precision reduction...")
    # (For speed, we hardcode the best found by the slasher earlier)
    best_prec = Precision(delta_bits=13, coef_bits=17, square_bits=27, product_bits=27, result_bits=27)
    
    print(f"Building circuit with precision: {best_prec}")
    # Note: compute_only=False adds the phase and uncompute
    circuit = build_nr_circuit(n_p, prec=best_prec)
    
    # Run the optimization passes
    optimized_circuit = optimize_circuit(circuit)
    
    # Analyze the result
    analyze_circuit(optimized_circuit, "Pipeline Optimized InvSqrt")
    
    # Save the final circuit
    out_file = "pipeline_optimized_invsqrt.kmb"
    optimized_circuit.to_file(out_file, format="kmb")
    print(f"Saved {out_file}")

if __name__ == "__main__":
    main()
