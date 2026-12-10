import kickmix as km
from src.kvc.pipeline import optimize_circuit

def test_pipeline_runs():
    builder = km.CircuitBuilder()
    q = builder.alloc_qubits(2)
    builder.cx(q[0], q[1])
    builder.cx(q[0], q[1]) # This should be cancelled
    circuit = builder.finish_circuit()
    
    optimized = optimize_circuit(circuit)
    assert optimized is not None
