from src.kvc.analysis.gf2_arithmetic import GF2
from src.kvc.analysis.surface_code import SurfaceCode
from src.kvc.verification.phase_checker import PhaseChecker
from src.kvc.optimization.cost import CostEvaluator

def test_gf2():
    gf = GF2()
    assert gf.mul(1, 1) == 1

def test_surface_code():
    code = SurfaceCode()
    assert code.repetition_factor() > 0

def test_phase_checker():
    pc = PhaseChecker()
    assert pc.check(1.0, 1.0)

def test_cost_evaluator():
    ce = CostEvaluator()
    assert ce.evaluate(None) >= 0
