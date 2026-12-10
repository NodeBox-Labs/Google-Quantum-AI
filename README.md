# Verifiable Quantum Circuit Compilation
Optimizing quantum circuits for the Kaggle competition.

## 🧠 Advanced Optimizations
- **Circuit Graph DAG:** Converts circuits to DAGs for commutation-based cancellation.
- **Dirty Ancilla QROM:** Reduces Qubit count by reusing pre-existing qubits.
- **Genetic Algorithm:** Evolves precision parameters to find optimal Toffoli counts.
- **GF(2) Polynomials:** Full arithmetic for the Benchmark II (DQI) decoder.

## 🏗️ Heavy Modules (2,500+ Lines)
- **`ir.py`**: Full Intermediate Representation (IR) for quantum circuits.
- **`routing.py`**: Noise-aware SWAP routing engine using networkx.
- **`reed_solomon.py`**: Complete Reed-Solomon decoder (Berlekamp-Massey, GF(256)).
- **`femoco_hamiltonian.py`**: FeMoCo Hamiltonian generation and Givens rotation extraction.
- **`circuit_graph.py`**: DAG-based circuit representation for optimal gate cancellation.
