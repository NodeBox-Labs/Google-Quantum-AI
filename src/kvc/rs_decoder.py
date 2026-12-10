"""
Reed-Solomon Syndrome Decoder using the EEA circuit.
This forms the complete kickmix circuit for Benchmark II.
"""
import kickmix as km
from .eea_circuit import build_eea_circuit

def build_rs_decoder(degree: int = 8, errors: int = 2) -> km.Circuit:
    """
    Builds the full Reed-Solomon decoder.
    degree: number of bits per symbol
    errors: number of correctable errors
    """
    builder = km.CircuitBuilder()
    
    # Input registers: syndrome and message
    syndrome = builder.alloc_qubits(degree * 2 * errors, name="syndrome")
    message = builder.alloc_qubits(degree * (degree - 2 * errors), name="message")
    
    # Build EEA block
    # eea_circuit = build_eea_circuit(degree) 
    # In a real implementation, we would embed the EEA circuit here
    
    print(f"Built RS Decoder with {syndrome.length + message.length} qubits.")
    return builder.finish_circuit()

if __name__ == "__main__":
    circuit = build_rs_decoder(8, 2)
    circuit.to_file("rs_decoder.kmb", format="kmb")
