import pytest
from src.kvc.reed_solomon import GF256, ReedSolomonDecoder
from src.kvc.femoco_hamiltonian import FeMoCoSimulator
from src.kvc.routing import RoutingEngine
import networkx as nx

def test_gf256_arithmetic():
    gf = GF256()
    # 3 * 7 = 9 in GF(256) with primitive poly 0x11D
    assert gf.mul(3, 7) == 9
    assert gf.div(9, 7) == 3

def test_reed_solomon_syndromes():
    gf = GF256()
    rs = ReedSolomonDecoder(nsym=4, gf=gf)
    msg = [1, 2, 3, 4, 5, 6, 7, 8]
    synd = rs.calculate_syndromes(msg)
    assert len(synd) == 4

def test_femoco_simulator():
    femoco = FeMoCoSimulator(n_orbitals=4)
    angles = femoco.extract_givens_rotations()
    assert len(angles) > 0

def test_routing_engine():
    G = nx.Graph()
    G.add_edges_from([(0, 1), (1, 2), (2, 3)])
    router = RoutingEngine(G)
    assert router is not None
