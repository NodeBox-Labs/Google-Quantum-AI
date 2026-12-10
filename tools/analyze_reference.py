"""
Runs the analyzer on the reference circuits to establish a baseline.
"""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1] / "verifiers" / "invsqrt"))
from nr_reference_circuit import build_nr_circuit, Precision
from src.kvc.analyzer import analyze_circuit

def main():
    print("Analyzing Reference InvSqrt Circuit...")
    circuit = build_nr_circuit(10, prec=Precision())
    analyze_circuit(circuit, "Reference InvSqrt (Baseline)")

if __name__ == "__main__":
    main()
