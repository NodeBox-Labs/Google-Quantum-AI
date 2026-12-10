from src.kvc.gf2_poly import GF2Poly
from src.kvc.noise_analyzer import calculate_error_bound

def test_gf2_poly():
    p1 = GF2Poly([1, 0, 1]) # x^2 + 1
    p2 = GF2Poly([1, 1])    # x + 1
    prod = p1.multiply(p2)  # x^3 + x^2 + x + 1
    assert prod.coeffs == [1, 1, 1, 1]

def test_noise_analyzer():
    assert calculate_error_bound(1e-6, 5.96e-8) == True
