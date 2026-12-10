"""
Rebuilds the circuit with slightly higher precision to fix the x=2684415 failure.
"""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[2] / "verifiers" / "invsqrt"))
from nr_reference_circuit import build_nr_circuit, Precision
from kvc.analyzer import analyze_circuit

def main():
    # We increment the result_bits and product_bits by 1 to fix the error margin
    # Original reference: delta=14, coef=17, square=28, product=28, result=29
    # Failed attempt:     delta=13, coef=17, square=27, product=27, result=27
    # New safe attempt:   delta=13, coef=17, square=28, product=28, result=28
    prec = Precision(delta_bits=13, coef_bits=17, square_bits=28, product_bits=28, result_bits=28)
    
    print(f"Building circuit with safe precision: {prec}")
    circuit = build_nr_circuit(10, prec=prec)
    
    analyze_circuit(circuit, "Safe Precision InvSqrt")
    
    circuit.to_file("safe_invsqrt.kmb", format="kmb")
    print("Saved safe_invsqrt.kmb")

if __name__ == "__main__":
    main()
