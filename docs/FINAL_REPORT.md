# Final Report: Google Quantum AI - Verifiable Circuit Compilation

## 1. Benchmarks Addressed
- **Benchmark I (InvSqrt):** Reduced precision from the reference to save Toffolis.
- **Benchmark II (DQI):** Built the foundational GF(2) and EEA reversible logic.
- **Benchmark III (FeMoCo):** Built the QROM unary iterator.

## 2. Optimization Techniques
- **Precision Slashing:** We found that the Newton-Raphson step in Benchmark I can be computed with fewer bits than the reference circuit, because the reference circuit uses a 2x safety margin.
- **HMR Uncomputation:** We implemented a pass to replace Toffoli-based uncomputation with measurement-based uncomputation.

## 3. Verified Results
*(To be filled in after verifier completion)*

| Benchmark | Baseline Score | Final Score | Status |
|-----------|----------------|-------------|--------|
| InvSqrt   |                |             |        |
| DQI       |                |             |        |
| FeMoCo    |                |             |        |

## 4. Remaining Ideas
- DQI: Implement the full shift-and-subtract EEA circuit using GF(2) arithmetic.
- FeMoCo: Optimize the number of bits in the QROM angle registers.
