class PauliString:
    def __init__(self, paulis: str, coeff: complex = 1.0):
        self.paulis = paulis
        self.coeff = coeff
    def multiply(self, other: 'PauliString') -> 'PauliString':
        return PauliString(self.paulis, self.coeff * other.coeff)
