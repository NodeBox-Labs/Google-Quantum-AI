"""Core compiler interfaces for verifiable quantum circuit compilation."""
import kickmix as km
from .utils import get_circuit_hash

def compile_and_save(circuit: km.Circuit, filepath: str):
    """Saves a circuit and returns its SHA-256 hash."""
    circuit.to_file(filepath, format="kmb")
    return get_circuit_hash(circuit)
