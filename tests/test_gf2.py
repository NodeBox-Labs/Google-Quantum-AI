import pytest
from src.kvc.gf2 import multiply_mod, inverse_mod

def test_multiply_mod():
    # Example over GF(2^8) with AES polynomial x^8 + x^4 + x^3 + x + 1 (0x11B)
    assert multiply_mod(0x53, 0xCA, 0x11B, 8) == 0x01 # Inverse relationship

def test_inverse_mod():
    irreducible = 0x11B
    degree = 8
    for a in range(1, 256):
        inv = inverse_mod(a, irreducible, degree)
        assert multiply_mod(a, inv, irreducible, degree) == 1
