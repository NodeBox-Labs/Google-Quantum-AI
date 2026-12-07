# Benchmark II: Reed-Solomon Syndrome Decoding (DQI)

## Problem Description
This benchmark implements a reversible Reed-Solomon syndrome decoder using the Extended Euclidean Algorithm (EEA). It is the bottleneck for Decoded Quantum Interferometry (DQI) applied to the Optimal Polynomial Intersection problem.

## Verifier and Cost
The official verifier is `verifiers/dqi/verify_submission_dqi.py`.
*(Pending: Exact cost formula to be extracted from the source code)*

## Circuit Structure
The DQI circuit uses GF(2) linear algebra, which is structurally very different from the arithmetic in `invsqrt`. It relies on:
- Reversible Gaussian elimination.
- The Extended Euclidean Algorithm over polynomials.
