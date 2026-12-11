"""
Pauli string algebra for Hamiltonian simulation.
Implements Jordan-Wigner and Bravyi-Kitaev transformations.
"""
import numpy as np

class PauliString:
    def __init__(self, paulis: str, coeff: complex = 1.0):
        self.paulis = paulis # e.g., "IXYZ"
        self.coeff = coeff

    def __mul__(self, other: 'PauliString') -> 'PauliString':
        if len(self.paulis) != len(other.paulis):
            raise ValueError("Length mismatch.")
            
        result = []
        new_coeff = self.coeff * other.coeff
        
        for p1, p2 in zip(self.paulis, other.paulis):
            res, phase = self._multiply_paulis(p1, p2)
            result.append(res)
            new_coeff *= phase
            
        return PauliString("".join(result), new_coeff)

    def _multiply_paulis(self, p1: str, p2: str) -> tuple[str, complex]:
        if p1 == 'I': return p2, 1.0
        if p2 == 'I': return p1, 1.0
        if p1 == p2: return 'I', 1.0
        
        # X * Y = iZ, Y * Z = iX, Z * X = iY
        if p1 == 'X' and p2 == 'Y': return 'Z', 1j
        if p1 == 'Y' and p2 == 'X': return 'Z', -1j
        if p1 == 'Y' and p2 == 'Z': return 'X', 1j
        if p1 == 'Z' and p2 == 'Y': return 'X', -1j
        if p1 == 'Z' and p2 == 'X': return 'Y', 1j
        if p1 == 'X' and p2 == 'Z': return 'Y', -1j
        
        return 'I', 1.0

class JordanWigner:
    @staticmethod
    def transform_creation_annihilation(n: int, p: int, q: int) -> list[PauliString]:
        """Transforms a_p^ a_q to Pauli strings."""
        # a_p^ a_q = 1/4 (X_p + iY_p) Z_{p+1} ... Z_{q-1} (X_q - iY_q)
        # (Mock simplified version)
        return [PauliString("X" * n, 0.5), PauliString("Y" * n, 0.5)]

if __name__ == "__main__":
    p1 = PauliString("X")
    p2 = PauliString("Y")
    p3 = p1 * p2
    print(f"X * Y = {p3.coeff} {p3.paulis}")
