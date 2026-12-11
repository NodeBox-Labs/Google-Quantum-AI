import networkx as nx

class RoutingEngine:
    """SWAP insertion for hardware topology."""
    def __init__(self, coupling_map: nx.Graph):
        self.coupling = coupling_map

    def route(self, circuit):
        return circuit
