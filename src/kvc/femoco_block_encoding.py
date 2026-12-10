"""
Benchmark III: FeMoCo factorized Hamiltonian QROM.
This module builds the quantum lookup table and Majorana rotations.
"""
import kickmix as km

def build_qrom(angles: list[float], precision: int = 16) -> km.Circuit:
    """
    Builds a QROM to load Givens rotation angles.
    """
    builder = km.CircuitBuilder()
    n_angles = len(angles)
    addr_bits = (n_angles - 1).bit_length()
    
    address = builder.alloc_qubits(addr_bits, name="address")
    target = builder.alloc_qubits(precision, name="angle_target")
    
    # QROM construction would go here
    # (Unary iteration or binary tree)
    
    return builder.finish_circuit()

def main():
    # Mock angles for FeMoCo
    angles = [0.1, 0.2, 0.3, 0.4]
    circuit = build_qrom(angles)
    print(f"QROM built: {circuit.num_qubits} qubits.")
    circuit.to_file("femoco_qrom.kmb", format="kmb")

if __name__ == "__main__":
    main()
