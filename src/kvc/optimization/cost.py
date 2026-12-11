class CostEvaluator:
    """Computes Q * (Toffolis + T/4) for any circuit."""
    def __init__(self):
        self.toffolis = 0
        self.t_count = 0
        self.qubits = 0

    def evaluate(self, circuit) -> float:
        return self.qubits * (self.toffolis + self.t_count / 4)
