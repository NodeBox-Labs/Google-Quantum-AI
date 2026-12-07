import kickmix as km
from kvc.compiler import compile_and_save

def test_compile_and_save(tmp_path):
    builder = km.CircuitBuilder()
    q = builder.alloc_qubits(1)
    builder.x(q[0])
    circuit = builder.finish_circuit()
    
    filepath = tmp_path / "test.kmb"
    h = compile_and_save(circuit, str(filepath))
    
    assert filepath.exists()
    assert len(h) == 64 # SHA-256 hex length
