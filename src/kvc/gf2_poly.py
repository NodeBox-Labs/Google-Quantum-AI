"""
Polynomial arithmetic over GF(2) for Reed-Solomon decoding.
"""
class GF2Poly:
    def __init__(self, coeffs: list[int]):
        # coeffs is a list of 0s and 1s, highest degree first
        self.coeffs = coeffs

    def degree(self) -> int:
        return len(self.coeffs) - 1

    def add(self, other: 'GF2Poly') -> 'GF2Poly':
        max_len = max(len(self.coeffs), len(other.coeffs))
        a = [0] * (max_len - len(self.coeffs)) + self.coeffs
        b = [0] * (max_len - len(other.coeffs)) + other.coeffs
        return GF2Poly([x ^ y for x, y in zip(a, b)])

    def multiply(self, other: 'GF2Poly') -> 'GF2Poly':
        res = [0] * (len(self.coeffs) + len(other.coeffs) - 1)
        for i, a in enumerate(reversed(self.coeffs)):
            if a:
                for j, b in enumerate(reversed(other.coeffs)):
                    if b:
                        res[len(res) - 1 - (i + j)] ^= 1
        return GF2Poly(res)
