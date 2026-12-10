import kickmix as km
from src.kvc.analyzer import analyze_circuit

def test_analyze_circuit(capsys):
    builder = km.CircuitBuilder()
    q = builder.alloc_qubits(2)
    builder.cx(q[0], q[1])
    circuit = builder.finish_circuit()
    
    score = analyze_circuit(circuit, "Test Circuit")
    captured = capsys.readouterr()
    assert "Test Circuit" in captured.out
    assert "Score" in captured.out
    assert score >= 0
