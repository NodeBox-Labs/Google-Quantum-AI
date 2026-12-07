import kickmix as km
from kvc.utils import get_circuit_hash

def test_hash_consistency():
    builder = km.CircuitBuilder()
    q = builder.alloc_qubits(1)
    builder.x(q[0])
    circuit = builder.finish_circuit()
    h1 = get_circuit_hash(circuit)
    h2 = get_circuit_hash(circuit)
    assert h1 == h2
