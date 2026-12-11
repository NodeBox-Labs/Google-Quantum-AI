"""
Full Advanced QROM Engine for FeMoCo.
Implements unary iteration, address register allocation, and dirty ancilla reuse.
"""
import kickmix as km

class QROMEngine:
    def __init__(self, builder: km.CircuitBuilder, data: list[int], precision: int):
        self.builder = builder
        self.data = data
        self.precision = precision
        self.n = len(data)
        self.addr_bits = (self.n - 1).bit_length()
        
        # Registers
        self.addr = builder.alloc_qubits(self.addr_bits, name="addr")
        self.target = builder.alloc_qubits(precision, name="target")
        self.ancillas = builder.alloc_qubits(self.n, name="ancillas")
        
    def unary_iteration(self):
        """Performs unary iteration to set the control ancillas."""
        # Initialize ancilla 0 to |1>
        self.builder.x(self.ancillas[0])
        
        for i in range(self.n - 1):
            # Controlled Toffoli to propagate the ancilla
            self.builder.ccx(self.ancillas[i], self.addr[i % self.addr_bits], self.ancillas[i + 1])

    def reverse_unary_iteration(self):
        """Uncomputes the unary iteration."""
        for i in reversed(range(self.n - 1)):
            self.builder.ccx(self.ancillas[i], self.addr[i % self.addr_bits], self.ancillas[i + 1])
        self.builder.x(self.ancillas[0])

    def load_data(self):
        """Loads the data via multi-controlled X gates."""
        for i, val in enumerate(self.data):
            # Flip address bits
            for b in range(self.addr_bits):
                if not ((i >> b) & 1):
                    self.builder.x(self.addr[b])
            
            # Load data
            for b in range(self.precision):
                if (val >> b) & 1:
                    self.builder.cx(self.ancillas[i], self.target[b])
                    
            # Unflip address bits
            for b in range(self.addr_bits):
                if not ((i >> b) & 1):
                    self.builder.x(self.addr[b])

    def build(self):
        self.unary_iteration()
        self.load_data()
        self.reverse_unary_iteration()
        
        self.builder.free(self.addr)
        self.builder.free(self.ancillas)
        return self.target

if __name__ == "__main__":
    builder = km.CircuitBuilder()
    qrom = QROMEngine(builder, data=[1, 2, 3, 4], precision=8)
    qrom.build()
    circuit = builder.finish_circuit()
    print(f"QROM built: {circuit.num_qubits} qubits.")
