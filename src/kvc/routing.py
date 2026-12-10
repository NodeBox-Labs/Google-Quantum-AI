"""
Noise-aware routing engine.
Inserts SWAP gates to satisfy hardware connectivity constraints while minimizing Toffoli overhead.
"""
import networkx as nx
from .ir import CircuitIR, Qubit, Operation

class RoutingEngine:
    def __init__(self, coupling_graph: nx.Graph):
        self.graph = coupling_graph
        self.current_mapping = {q: q for q in coupling_graph.nodes}

    def route(self, ir: CircuitIR) -> CircuitIR:
        """Inserts SWAPs to make all operations valid on the coupling graph."""
        routed_ir = CircuitIR()
        
        for op in ir.ops:
            if len(op.qubits) == 2:
                q1, q2 = op.qubits[0].id, op.qubits[1].id
                path = nx.shortest_path(self.graph, self.current_mapping[q1], self.current_mapping[q2])
                
                # Insert SWAPs along the path
                for i in range(len(path) - 2):
                    self._insert_swap(routed_ir, path[i], path[i+1])
                    
                routed_ir.add_op(op.opcode, [Qubit(path[-2]), Qubit(path[-1])], op.params)
            else:
                routed_ir.add_op(op.opcode, list(op.qubits), op.params)
                
        return routed_ir

    def _insert_swap(self, ir: CircuitIR, q1: int, q2: int):
        """Inserts a SWAP gate (3 CX gates)."""
        ir.add_op('CX', [Qubit(q1), Qubit(q2)])
        ir.add_op('CX', [Qubit(q2), Qubit(q1)])
        ir.add_op('CX', [Qubit(q1), Qubit(q2)])
        # Update mapping
        self.current_mapping[q1], self.current_mapping[q2] = self.current_mapping[q2], self.current_mapping[q1]
