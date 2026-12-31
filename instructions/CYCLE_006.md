# Cycle 006 — implement the non-recurrent Deep Transformer baseline

**Status:** Ready for Sarvam  
**Target repository:** `alphamax7/ffhq-diffusion-rs`, branch `main`  
**Research question:** Does recurrent latent-state computation improve OOD directed reachability compared with recurrent full-sequence computation at matched inference FLOPs?

## Objective

Implement a conventional, non-recurrent full-sequence Transformer baseline for K2 directed reachability. The research plan requires three model families: Deep Transformer, Looped Transformer, and CLN-0. The two recurrent models now pass their tiny-batch fit gates; the third baseline is the remaining architecture-level blocker before the pilot.

## Authority and scope

Sarvam may modify the entire FFHQ repository where justified. Preserve unrelated functionality where practical. You may restructure model code, APIs, training paths, tests, and documentation. Explain broad changes and regressions. Do not weaken existing tests or alter task labels to obtain a pass.

## Required model semantics

1. Use the same K2 graph input information, directed adjacency semantics, node flags, active-node mask, and shared four-hop equivariant graph encoder semantics as the recurrent models. Do not provide the baseline with extra graph or target information.
2. Process the full node sequence with a stack of ordinary Transformer blocks. Blocks are non-recurrent and have independent parameters; do not share one block across depth. Use the existing attention/MLP primitives where appropriate.
3. Preserve node-permutation equivariance through the sequence stack and graph-level permutation invariance through a correctly masked invariant readout. Avoid absolute slot embeddings or other slot-index-specific operations unless a mathematically justified equivariant construction is used.
4. Use the same binary reachability target, BCE-with-logits objective, and deterministic data interfaces as CLN-0 and Looped.
5. Keep model configuration explicit and serializable/flat-parameter conversion consistent with the existing model APIs. Ensure all trainable parameters participate in forward/backward and finite-difference checks.
6. Do not claim matched compute merely because layer counts match. Report parameter count and estimated inference FLOPs/example for all three models if a trustworthy accounting path already exists; otherwise document what is missing and propose a follow-up accounting gate. Do not tune on test data.

## Required validation

- Add a Deep Transformer model test covering forward output shape/finite values and parameter round-trip if the architecture uses flat parameters.
- Add a node-permutation equivariance/invariance test with the same permutation convention used by K2 tests.
- Add finite-difference gradient checks for representative parameters from the input encoder, attention, MLP, and readout; include all distinct parameter groups in the check where feasible.
- Add `deep_transformer_can_overfit_a_tiny_batch` using the same deterministic 16-example TRAIN batch and graph encodings as the existing CLN-0/Looped tests. Use a deterministic model seed and report initial, best and final BCE over 80 steps.
- Predeclare the same fit threshold: best BCE < 0.85 × initial BCE. Keep both existing recurrent fit tests unchanged and passing.
- Preserve all K2 data tests, recurrent invariance/equivariance tests, and both recurrent finite-difference tests.
- Keep the existing BPE mismatch out of scope.

If the Deep Transformer cannot meet the tiny-batch threshold, diagnose representation, gradients, masking, optimizer integration and update norms before changing optimizer defaults or weakening the threshold. Report measured root cause and any fix.

## Acceptance

- Deep Transformer is a genuinely non-recurrent stack with independently parameterized blocks.
- It receives the same graph information and label supervision as the recurrent models.
- Permutation and finite-difference tests pass.
- Its tiny-batch fit test passes the unchanged relative threshold.
- Both recurrent tiny-batch tests and existing K2 tests remain passing.
- Architecture, parameter count, config and test results are documented.
- No pilot or OOD training is started in this cycle.

## Commands for the user

```bash
cargo test --release --test k2 --test k2_model -- --nocapture
cargo test --release -- --nocapture
```

Report the post-pull commit SHA and raw output. The known BPE round-trip mismatch (272 actual vocabulary entries versus 300 expected) remains a separate issue and is not a Cycle 006 acceptance failure.

## Sarvam report

Include:
1. Commit SHA and parent.
2. Files changed and rationale.
3. Architecture equations/diagram and confirmation blocks are not weight-shared.
4. Input encoder, masks, readout and permutation semantics.
5. Config, parameter count, and compute-accounting status.
6. Exact tiny-batch data/encoding/model seed and initial/best/final BCE.
7. Finite-difference parameter groups and worst errors.
8. Raw test commands/results and regressions.
9. Untested risks.

**Gate:** Cycle 006 is not accepted until the user supplies post-pull Rust output showing the Deep Transformer tests and all existing K2 model/data tests pass.
