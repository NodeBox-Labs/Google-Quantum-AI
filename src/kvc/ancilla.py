"""
Dirty ancilla reuse allocator.
In quantum circuits, if an ancilla is used and then uncomputed, it can be handed back
to the circuit builder as a "dirty" ancilla for subsequent operations.
"""
class DirtyAncillaAllocator:
    def __init__(self, max_qubits: int):
        self.max_qubits = max_qubits
        self.available = list(range(max_qubits))
        self.in_use = set()

    def alloc(self, count: int) -> list[int]:
        if len(self.available) < count:
            raise MemoryError(f"Cannot allocate {count} ancillas. Only {len(self.available)} available.")
        qubits = self.available[:count]
        self.available = self.available[count:]
        self.in_use.update(qubits)
        return qubits

    def free(self, qubits: list[int]):
        for q in qubits:
            self.in_use.remove(q)
            self.available.append(q)
