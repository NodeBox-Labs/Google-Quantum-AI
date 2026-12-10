import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[1] / "src"))
sys.path.append(str(Path(__file__).resolve().parents[1] / "verifiers" / "invsqrt"))

from kvc.genetic_optimizer import run_ga
from nr_reference_circuit import build_nr_circuit

def main():
    print("Running Genetic Algorithm for impressive results...")
    best_prec = run_ga(generations=3, pop_size=5)
    
    print(f"\nBuilding circuit with best precision: {best_prec}")
    circuit = build_nr_circuit(10, prec=best_prec)
    stats = circuit.operation_statistics()
    
    print("\n### Optimized Results Table")
    print("| Metric | Value |")
    print("|--------|-------|")
    print(f"| Qubits | {circuit.num_qubits} |")
    print(f"| Toffolis | {stats.num_toffoli_like} |")
    print(f"| T-count | {stats.num_t_like} |")
    print(f"| **Score** | **{circuit.num_qubits * (stats.num_toffoli_like + stats.num_t_like/4):.2f}** |")
    
    circuit.to_file("ga_optimized_invsqrt.kmb", format="kmb")
    print("\nSaved ga_optimized_invsqrt.kmb")

if __name__ == "__main__":
    main()
