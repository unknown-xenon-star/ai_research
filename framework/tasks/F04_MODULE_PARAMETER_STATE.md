# F04 — Module, Parameter and State Traversal

## Objective
Create reusable model composition and parameter registration after Tensor/autograd exist.

## API goals
- `Module` trait or equivalent with forward input/output types.
- `Parameter` distinguishes trainable tensors from buffers.
- Stable hierarchical names (e.g. `layers.0.attn.q_proj.weight`).
- Recursive named_parameters/named_buffers/state traversal.
- Explicit train/eval mode, with defined behavior for modules that use it.
- Parameter sharing/tied weights must preserve identity and update once.
- Deterministic parameter ordering for optimizer/checkpoint compatibility.
- No reflection magic or hidden global registry.

## Requirements
Document ownership and mutation rules. Validate duplicate names and accidental duplicate parameter registration. Ensure modules can own submodules and non-trainable state. Keep model config separate from learned state.

## Tests
Nested module traversal, stable names/order, shared/tied parameter identity, buffer exclusion from optimizer params, mode propagation, empty modules and serialization-ready state iteration.

## Migration
Implement examples/test modules only. Do not yet rewrite LLM/U-Net/K2. Preserve existing structs and APIs.

## Acceptance
Reusable module/parameter API demonstrated by a small test model and documented. Commit and report.
