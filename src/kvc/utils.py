import hashlib
import io
import kickmix as km

def get_circuit_hash(circuit: km.Circuit) -> str:
    """Returns the SHA-256 hash of the .kmb serialization."""
    buf = io.BytesIO()
    circuit.to_file(buf, format='kmb')
    return hashlib.sha256(buf.getvalue()).hexdigest()
