# PLAN

## Phase 0 & 1: Baseline and Setup (Completed)
- We measured the baseline `invsqrt` circuit and set up the GitHub repo with CI.
- Baseline circuit (reference): ~7,800 Toffolis, 254 Qubits.
- Cost formula: `score = Q * (Toffolis + T/4)`

## Phase 2: Optimization (In Progress)
- **Experiment 1:** Reduced precision bits in the Newton-Raphson approximation.
- New Precision: `delta=13, coef=17, square=27, product=27, result=27`
- Result: **7,291 Toffolis** (a ~6.5% reduction).
- Theoretical max error: `5.29e-08` (Tolerance is `5.96e-08`). PASS.
- Currently running the official verifier on `optimized_invsqrt.kmb`.

## Phase 3: Repo Setup (Completed)
- CI pipeline with pytest is working.

## Phase 2.5: Advanced Optimization Passes
- We have implemented HMR-based measurement uncomputation.
- We have added a dirty ancilla allocator to reduce Q (qubit count).
- We have implemented a peephole pass for gate cancellation.
