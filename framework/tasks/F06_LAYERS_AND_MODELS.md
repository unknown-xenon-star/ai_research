# F06 — Reusable Layers and Model Composition

## Objective
Implement composable neural-network layers using Module, Parameter, Tensor and functional ops.

## Initial layer set
Linear, Embedding, RMSNorm/LayerNorm (only variants actually implemented), SiLU, SwiGLU, residual block, multi-head causal self-attention, positional/RoPE module, and a small sequential/container module.

## Design
- Config structs validate divisibility and dimensions at construction.
- Parameters are registered exactly once with stable names.
- Forward APIs return structured errors, not panic on user shape errors.
- Cache/intermediate retention is explicit and compatible with autograd.
- Weight tying is supported and tested.
- Avoid allocating host Vecs between every layer; preserve device residency.
- No hard-coded LLM-only assumptions in general-purpose layers.

## Validation
Build a tiny decoder block and a tiny MLP using only public framework APIs. Compare outputs to existing legacy implementation within stated tolerance. Check finite gradients and parameter counts.

## Migration
Do not yet replace all production paths. Keep old model APIs and demonstrate adapter parity.

## Acceptance
Examples compile/run; parity evidence exists; no unsupported feature claims. Commit and report.
