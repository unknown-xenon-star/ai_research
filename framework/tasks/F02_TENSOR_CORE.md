# F02 — Tensor Core and Storage Abstraction

## Objective
Introduce the smallest useful Tensor abstraction without rewriting kernels or adding autograd.

## Requirements
- Define explicit shape, dtype and device metadata.
- Start with only dtypes/backends genuinely supported by current code (likely f32 + CUDA; CPU support only if implemented and tested).
- Validate shape products and byte/element counts with checked arithmetic.
- Define contiguous row-major layout explicitly. Do not claim general strides unless implemented.
- Separate tensor metadata from storage; support owned host data and device allocation with clear lifetime.
- Provide safe constructors from host slices, zeros, shape-checked copies and explicit host download.
- Avoid implicit device-to-host copies in ordinary operations.
- Make device/context compatibility explicit; reject cross-context operations unless a safe transfer exists.
- Keep raw CUDA pointers private or strongly encapsulated.
- Avoid Clone semantics that accidentally duplicate large buffers or create unclear aliasing.

## Tests
Shape validation, overflow, zero dimensions, data length mismatch, dtype/device mismatch, copy round-trip (GPU test may skip only with explicit reason), storage drop/reuse, and no unintended copies where observable.

## Migration
Do not change model implementations yet. Add adapter methods around existing `Gpu`/`Buffer`. Preserve old APIs.

## Acceptance
Tensor invariants documented; all CPU-available tests run; GPU round-trip executed on hardware or explicitly reported unrun. No unsafe pointer leaks in public API. Commit and report.
