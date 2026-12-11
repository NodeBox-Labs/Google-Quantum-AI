class CostEvaluator:
    def evaluate(self, qubits: int, toffolis: int, t: int) -> float:
        return qubits * (toffolis + t / 4)
