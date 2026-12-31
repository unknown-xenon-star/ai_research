# F00 — Repository Audit (No Code Changes)

## Objective
Create a precise map of the current implementation before designing abstractions. This is analysis-only: do not modify Rust source, tests, Cargo dependencies, PTX or existing research results.

## Inspect
Repository `alphamax7/ffhq-diffusion-rs`, current default branch and HEAD. Inspect all tracked source paths, Cargo/build configuration, tests, PTX files, tools and documentation. Read these completely where relevant:
- `src/gpu.rs`, `src/kernels.rs`, `src/llm.rs`, `src/llm_model.rs`
- `src/unet.rs`, `src/jepa/**`, `src/k2/**`
- all binaries under `src/bin/**`
- `src/data.rs`, `src/bpe.rs`, `src/ckpt.rs`
- test modules and `AUDIT.md`, `FINDINGS.md`, `README.md`, `USAGE.md`.

## Report
1. Actual repository HEAD and clean/dirty state.
2. File/line/function inventory by subsystem.
3. Tensor representation: host Vec, device Buffer, shape conventions, layout assumptions, ownership and copies.
4. GPU lifecycle, context assumptions, allocation pool, module/function cache, synchronization and error handling.
5. Autograd/backprop: where gradients are manually computed, caches retained, accumulation performed and optimizer state stored.
6. Parameter/state traversal duplication and checkpoint formats.
7. Repeated abstractions and coupling across LLM/U-Net/JEPA/K2.
8. Public APIs and binary-only logic.
9. Test coverage, GPU-dependent skips, parity/finite-difference/property tests and known failures.
10. Risks: unsafe code, panics, unchecked shape arithmetic, global mutable switches, hidden host/device transfers, device/context lifetime.
11. Recommended target module tree and dependency direction.
12. A staged migration plan with smallest safe first change.

Distinguish verified source facts, historical documentation, measured results, and hypotheses. Correct stale documentation only in the report; do not edit source or docs in this task.

## Deliverables
Create `FRAMEWORK_AUDIT.md` in the implementation repository and a concise evidence entry in its README or audit log only if requested by repository conventions. Commit the report. Update `framework/PROGRESS.md` here only after confirming the report exists and is committed.

## Acceptance
- No implementation files changed.
- All major subsystems listed above are covered.
- Every claim has file/function references or is explicitly labelled inference.
- No proposed architecture assumes capabilities that current backend cannot support.
- Commit SHA and exact paths reported.
