"""
Unified optimization pipeline for all three benchmarks.
"""
import kickmix as km
from .uncompute import optimize_uncompute
from .peephole import cancel_gates

def optimize_circuit(circuit: km.Circuit) -> km.Circuit:
    """Runs all optimization passes sequentially."""
    print("Starting optimization pipeline...")
    
    circuit = cancel_gates(circuit)
    circuit = optimize_uncompute(circuit)
    
    stats = circuit.operation_statistics()
    print(f"Optimization complete. Toffolis: {stats.num_toffoli_like} | T-count: {stats.num_t_like}")
    return circuit
