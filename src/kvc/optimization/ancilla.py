class AncillaManager:
    """Dirty ancilla reuse and qubit mapping."""
    def __init__(self, max_qubits: int):
        self.max_qubits = max_qubits
        self.free = list(range(max_qubits))

    def alloc(self, n: int) -> list:
        if len(self.free) < n:
            raise MemoryError("Not enough ancillas")
        qs = self.free[:n]
        self.free = self.free[n:]
        return qs

    def free_qubits(self, qs: list):
        self.free.extend(qs)
