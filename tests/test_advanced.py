import pytest
from src.kvc.genetic_optimizer import mutate
from src.kvc.qec_overhead import compute_R, compute_total_cost
from src.kvc.advanced_qrom import build_babbush_qrom
import kickmix as km

def test_mutation():
    prec = mutate(km.Precision(13, 17, 28, 28, 28))
    assert prec.delta_bits >= 8

def test_qec_overhead():
    assert compute_R(0.02) == float('inf')
    assert compute_R(0.001) > 0
    assert compute_total_cost(10, 10, 0.001) > 0

def test_qrom_builder():
    builder = km.CircuitBuilder()
    target = build_babbush_qrom([1, 2, 3, 4], 8, builder)
    assert target is not None
