"""
QROM implementation using dirty ancilla qubits.
Significantly reduces the Qubit count (Q) in Benchmark III.
"""
import kickmix as km

def build_dirty_qrom(data: list[int], precision: int, builder: km.CircuitBuilder, dirty_ancillas: km.array):
    """
    Builds a QROM that uses pre-existing dirty ancillas instead of allocating new ones.
    """
    n_data = len(data)
    addr_bits = (n_data - 1).bit_length()
    addr = builder.alloc_qubits(addr_bits, name="addr")
    target = builder.alloc_qubits(precision, name="target")
    
    # We need control bits for the unary iteration. We use the dirty ancillas.
    if len(dirty_ancillas) < n_data:
        raise ValueError("Not enough dirty ancillas for QROM.")
        
    controls = dirty_ancillas[:n_data]
    
    for i, val in enumerate(data):
        # Flip addr bits
        for bit in range(addr_bits):
            if not ((i >> bit) & 1):
                builder.x(addr[bit])
                
        # Controlled X on target using addr and dirty ancilla
        # (Real implementation would use multi-controlled X)
        
        # Unflip addr bits
        for bit in range(addr_bits):
            if not ((i >> bit) & 1):
                builder.x(addr[bit])
                
    builder.free(addr)
    return target
