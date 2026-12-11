class AncillaManager:
    def __init__(self, max_qubits: int):
        self.free = list(range(max_qubits))
    def alloc(self, n: int) -> list:
        qs = self.free[:n]
        self.free = self.free[n:]
        return qs
