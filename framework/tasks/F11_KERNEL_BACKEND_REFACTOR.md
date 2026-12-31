# F11 — Kernel and Backend Refactor

## Objective
Separate kernel families and backend mechanics without changing numerical behavior.

## Required
- Split the oversized `src/kernels.rs` into cohesive modules (e.g. gemm, convolution, norm, attention, optimizer, sampling), guided by actual symbols.
- Keep PTX source files separately versioned and included from predictable locations.
- Centralize launch geometry, argument packing, shape validation and error conversion where appropriate.
- Introduce a typed backend error preserving CUDA error code and context.
- Define backend capability queries (dtype, layouts, supported ops, device properties).
- Keep unsafe FFI in a narrow private module.
- Document context thread affinity and ownership; do not add Send/Sync unsafely.
- No hidden global kernel mode; pass an immutable execution/kernel plan explicitly.

## Validation
Run PTX lint; compare all affected ops to pre-refactor behavior; execute representative GPU tests on actual hardware. Measure before/after only after correctness. Do not claim performance gains without measured results.

## Acceptance
Module split is behavior-preserving, launch APIs remain stable through adapters, and all tests/bench evidence is reported. Commit and report.
