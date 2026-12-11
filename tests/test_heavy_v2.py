from src.kvc.surface_code import RotatedSurfaceCode
from src.kvc.pauli_algebra import PauliString
from src.kvc.statevector_sim import StatevectorSimulator
from src.kvc.qrom_engine import QROMEngine
import kickmix as km

def test_surface_code():
    code = RotatedSurfaceCode(3, 0.001)
    R = code.compute_repetition_factor()
    assert R > 0

def test_pauli_algebra():
    p1 = PauliString("X")
    p2 = PauliString("Y")
    p3 = p1 * p2
    assert p3.paulis == "Z"
    assert p3.coeff == 1j

def test_statevector():
    sim = StatevectorSimulator(2)
    sim.apply_x(0)
    probs = sim.get_probabilities()
    assert probs[1] == 1.0

def test_qrom():
    builder = km.CircuitBuilder()
    qrom = QROMEngine(builder, [1,2,3,4], 8)
    target = qrom.build()
    assert target is not None
