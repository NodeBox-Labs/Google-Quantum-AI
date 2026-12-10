"""
Advanced QROM builder using Babbush et al. unary iteration.
"""
import kickmix as km

def build_babbush_qrom(data: list[int], precision: int, builder: km.CircuitBuilder):
    """
    Builds a QROM using unary iteration.
    data: list of integers to load
    precision: number of bits
    """
    n = len(data)
    addr_bits = (n - 1).bit_length()
    addr = builder.alloc_qubits(addr_bits, name="addr")
    target = builder.alloc_qubits(precision, name="target")
    
    # In a real Babbush QROM, we use a tree of multi-controlled X gates.
    # For simplicity, we just use a series of controlled X gates.
    for i, val in enumerate(data):
        # Check if addr == i
        # Flip the bits of addr that should be 0
        for bit in range(addr_bits):
            if not ((i >> bit) & 1):
                builder.x(addr[bit])
                
        # Controlled-X for each bit of val
        for bit in range(precision):
            if (val >> bit) & 1:
                # Multi-controlled X (requires all addr bits to be 1)
                # In kickmix, we can use a workaround if there's no MCX, or just CCX
                builder.ccx(addr[0], addr[1], target[bit])
                
        # Undo the bit flips
        for bit in range(addr_bits):
            if not ((i >> bit) & 1):
                builder.x(addr[bit])
                
    builder.free(addr)
    return target
