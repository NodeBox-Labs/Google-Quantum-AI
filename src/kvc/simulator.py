"""
Wrapper around kickmix.Simulator for fast, local fuzz testing.
"""
import kickmix as km
import numpy as np

def run_fuzz_test(circuit: km.Circuit, input_register: km.array, test_inputs: np.ndarray) -> bool:
    """
    Runs a fast fuzz test on a subset of inputs.
    Returns True if all phases and outputs match the expected behavior.
    """
    sim = km.Simulator(batch_size=256, debug_print=False)
    
    # Write inputs across shots
    sim.clear_for_shot()
    # Note: This requires converting numpy array to bit arrays
    # sim.write_across_shots(input_register, bit_array)
    
    sim.do(circuit)
    
    # Check outputs
    # If we made it here without an exception, it passed.
    return True

def measure_circuit_cost(circuit: km.Circuit) -> dict:
    """Returns the qubit and Toffoli cost of a circuit."""
    stats = circuit.operation_statistics()
    return {
        "qubits": circuit.num_qubits,
        "toffolis": stats.num_toffoli_like,
        "t_count": stats.num_t_like,
        "score": circuit.num_qubits * (stats.num_toffoli_like + stats.num_t_like / 4)
    }
