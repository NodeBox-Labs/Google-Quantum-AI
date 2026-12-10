"""
Intermediate Representation (IR) for the Verifiable Quantum Compiler.
Provides a low-level, hardware-agnostic representation of kickmix circuits.
"""
import dataclasses
from typing import List, Dict, Tuple, Any

@dataclasses.dataclass
class Qubit:
    id: int
    is_dirty: bool = False
    is_classical: bool = False

@dataclasses.dataclass
class Operation:
    opcode: str
    qubits: Tuple[Qubit, ...]
    params: Tuple[float, ...] = ()
    condition: Optional[str] = None

class CircuitIR:
    def __init__(self):
        self.qubits: Dict[int, Qubit] = {}
        self.ops: List[Operation] = []
        self.num_qubits = 0

    def alloc_qubit(self, dirty: bool = False) -> Qubit:
        q = Qubit(self.num_qubits, is_dirty=dirty)
        self.qubits[self.num_qubits] = q
        self.num_qubits += 1
        return q

    def add_op(self, opcode: str, qubits: List[Qubit], params: Tuple[float, ...] = (), condition: str = None):
        self.ops.append(Operation(opcode, tuple(qubits), params, condition))

    def __len__(self):
        return len(self.ops)

    def compile_to_kickmix(self) -> 'km.Circuit':
        """Translates the IR into a kickmix circuit."""
        import kickmix as km
        builder = km.CircuitBuilder()
        # Mapping from IR Qubit to kickmix q
        qmap = {}
        for q in self.qubits.values():
            qmap[q.id] = builder.alloc_qubits(1)[0]
            
        for op in self.ops:
            if op.opcode == 'X':
                builder.x(qmap[op.qubits[0].id])
            elif op.opcode == 'CX':
                builder.cx(qmap[op.qubits[0].id], qmap[op.qubits[1].id])
            elif op.opcode == 'CCX':
                builder.ccx(qmap[op.qubits[0].id], qmap[op.qubits[1].id], qmap[op.qubits[2].id])
            # ... (full opcode dispatch would go here)
            
        return builder.finish_circuit()
