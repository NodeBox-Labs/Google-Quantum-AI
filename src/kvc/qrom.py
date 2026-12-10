"""
Quantum Read-Only Memory (QROM) for loading classical data.
Used heavily in Benchmark III (FeMoCo).
"""
import kickmix as km

def build_qrom_unary(data: list[float], precision: int, builder: km.CircuitBuilder):
    """
    Builds a QROM using unary iteration (Babbush et al.).
    data: list of floats to load
    precision: number of fractional bits to encode
    """
    n_data = len(data)
    addr_bits = (n_data - 1).bit_length()
    
    addr = builder.alloc_qubits(addr_bits, name="addr")
    target = builder.alloc_qubits(precision, name="target")
    
    # Encode data to integers
    int_data = [int(val * (1 << precision)) for val in data]
    
    # Unary iteration logic
    # For each address i, if addr == i, XOR int_data[i] into target.
    # This is a simplified representation.
    for i in range(n_data):
        # In a real circuit, we use multi-controlled X gates based on addr bits
        pass
        
    builder.free(addr)
    return target

def main():
    print("QROM Unary Iterator Module Loaded")

if __name__ == "__main__":
    main()
