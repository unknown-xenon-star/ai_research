# F01 — Architecture Boundaries and Migration Plan

## Objective
Translate the F00 audit into an implementable architecture. Do not implement Tensor/autograd yet.

## Required design
Propose a layered crate structure with one-way dependencies:
1. core metadata/errors/device/dtype/shape;
2. tensor storage and backend interface;
3. functional operations;
4. autograd;
5. nn modules/parameters/layers;
6. optimizers/losses;
7. data pipeline;
8. training/checkpoint utilities;
9. applications: LLM, diffusion/U-Net, JEPA, K2 and binaries.

Keep CUDA driver FFI and PTX private to the backend. Define how CPU reference operations and CUDA operations are selected without global hidden switches. Document context ownership/thread-safety constraints. Avoid pretending the existing CUDA backend supports arbitrary dtype, strides, streams or devices if it does not.

## Compatibility
- Preserve current public paths initially; use adapters/re-exports.
- Preserve binary names and CLI behavior.
- No breaking migration of existing models in this task.
- Frozen K2 Cycle 010 artifacts/protocol are read-only.
- Define deprecation policy and how compatibility wrappers will be removed, if ever.

## Deliverables
Add `FRAMEWORK_ARCHITECTURE.md` containing module diagram, dependency rules, API sketches, error model, device model, migration order, invariants and explicit non-goals. Add a short ADR for any irreversible choice.

## Acceptance
Architecture is consistent with actual F00 findings, has no dependency cycles, explains host/device tensor ownership, and defines incremental coexistence with old APIs. Commit and report evidence. Then advance pointer.
