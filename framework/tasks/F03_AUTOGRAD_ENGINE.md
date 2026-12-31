# F03 — Autograd Engine

## Objective
Build a small explicit reverse-mode automatic differentiation system on top of Tensor. Do not migrate production models yet.

## Requirements
- Define graph nodes/tape, operation context, parent edges and gradient accumulation.
- Support scalar and non-scalar outputs with explicit reduction semantics.
- Backward must validate gradient shape and reject invalid graph/device combinations.
- Define graph lifetime, retain_graph behavior (or explicitly omit it), and memory release.
- Handle shared subgraphs and multiple downstream gradient contributions correctly.
- No hidden global tape; use an explicit graph/context or clearly scoped recording guard.
- Separate differentiable operation implementations from backend kernel launchers.
- Start with a deliberately small set: add, multiply, matmul, sum/mean, reshape/view only if storage semantics allow, ReLU or SiLU, and a basic normalization only after derivation.
- State gradient formulas and edge cases in docs.
- Numerical stability and deterministic behavior are required.

## Tests
Finite differences for every op; scalar and batched shapes; broadcast rules only if deliberately supported; repeated use/shared graph; gradient accumulation; disconnected tensors; zero-size and invalid shapes; CPU reference vs CUDA parity when available.

## Constraints
Do not claim PyTorch parity. Do not add higher-order gradients, sparse gradients, custom autograd or broadcasting until explicitly designed. Keep manual LLM/U-Net paths unchanged.

## Acceptance
Backward graph is explicit, tested and documented; no production model migration; existing test suites remain unchanged and pass to the extent executable. Commit and report.
