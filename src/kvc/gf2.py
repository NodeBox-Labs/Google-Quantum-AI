"""
GF(2) and GF(2^m) arithmetic for Reed-Solomon decoding.
Implements polynomial addition (XOR), multiplication, and division.
"""
import numpy as np

class GF2Polynomial:
    def __init__(self, bits: int, degree: int = 32):
        self.bits = bits
        self.degree = degree

    def __xor__(self, other: 'GF2Polynomial') -> 'GF2Polynomial':
        return GF2Polynomial(self.bits ^ other.bits, self.degree)

    def __lshift__(self, n: int) -> 'GF2Polynomial':
        return GF2Polynomial((self.bits << n) & ((1 << self.degree) - 1), self.degree)

    def __rshift__(self, n: int) -> 'GF2Polynomial':
        return GF2Polynomial(self.bits >> n, self.degree)

    def __repr__(self):
        return f"GF2Poly(0b{self.bits:b})"

def multiply_mod(a: int, b: int, irreducible: int, degree: int) -> int:
    """Multiplies two polynomials modulo an irreducible polynomial."""
    result = 0
    for i in range(degree):
        if (b >> i) & 1:
            result ^= (a << i)
    # Reduce modulo irreducible polynomial
    for i in range(2 * degree - 2, degree - 1, -1):
        if (result >> i) & 1:
            result ^= (irreducible << (i - degree))
    return result

def inverse_mod(a: int, irreducible: int, degree: int) -> int:
    """Extended Euclidean Algorithm to find the inverse of 'a' mod 'irreducible'."""
    u, v = a, irreducible
    g1, g2 = 1, 0
    while u != 1:
        j = u.bit_length() - v.bit_length()
        if j < 0:
            u, v = v, u
            g1, g2 = g2, g1
            j = -j
        u ^= (v << j)
        g1 ^= (g2 << j)
    return g1
