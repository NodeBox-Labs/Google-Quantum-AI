"""
Circuit analyzer: calculates cost breakdowns and prints Markdown tables.
"""
import kickmix as km

def analyze_circuit(circuit: km.Circuit, name: str):
    """Prints a detailed breakdown of the circuit's cost."""
    stats = circuit.operation_statistics()
    qubits = circuit.num_qubits
    toffolis = stats.num_toffoli_like
    t_count = stats.num_t_like
    rotations = stats.num_z_pow(min_clifford_hierarchy_level=4)
    
    # Toffoli equivalent cost: Toffolis + T/4
    toffoli_equiv = toffolis + (t_count / 4)
    score = qubits * toffoli_equiv
    
    print(f"### Circuit Analysis: {name}")
    print("| Metric | Value |")
    print("|--------|-------|")
    print(f"| Qubits (Q) | {qubits} |")
    print(f"| Toffoli count | {toffolis} |")
    print(f"| T count | {t_count} |")
    print(f"| Rotations (Z_POW) | {rotations} |")
    print(f"| **Score (Q * C)** | **{score:.2f}** |")
    print()
    return score
