# F05 — Functional Operations

## Objective
Build a consistent functional API over Tensor/backend operations.

## Required operation families
- elementwise arithmetic and activation;
- reductions with explicit axes/keep-dims semantics;
- matrix multiplication with shape checks;
- normalization primitives;
- embedding gather/scatter;
- softmax/log-softmax and cross-entropy;
- attention primitives/masks;
- convolution and image layout operations needed by U-Net.

## Contracts
For every operation document input/output shapes, dtype, device, layout, numerical behavior, gradient behavior and supported limits. Validate dimensions before launch. Keep low-level PTX launch details private. No operation may silently download tensors or allocate unbounded temporary memory.

Use shared implementations and backend dispatch; do not duplicate CPU and CUDA formulas unnecessarily. Keep exact legacy wrappers until parity is established.

## Tests
Shape/error tests, CPU references, finite differences, randomized small shapes and CUDA parity where available. Include non-multiple tile dimensions and edge cases. Benchmark only after correctness.

## Acceptance
At least the core operation set is exposed consistently; old wrappers still work; test coverage is documented. Commit and report.
