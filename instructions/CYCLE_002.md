# Cycle 002 — Verify model-level node-permutation invariance

**Status:** Ready for Sarvam  
**Target repository:** `alphamax7/ffhq-diffusion-rs`  
**Target branch:** `main`  
**Research source of truth:** `proof/claims-and-proof-status.md` (R3/R4), `proof/representation-and-models.md` §2–3, and `findings.md`  
**Scope:** deterministic model-level permutation regression tests, with a minimal correctness fix only if a test exposes a genuine violation. Do not begin the deep Transformer or large training runs in this cycle.

## 1. Evidence reviewed

Cycle 001 commit `3f928f50acc88e3717350171c264aa29c34bfd51` was inspected against parent `e3a389e98989ead7675800b285c6442132478dbc`.

The commit changed only:
- `LOOP.md`
- `k2/README.md`
- `src/bin/k2.rs`
- `src/k2/data.rs`
- `src/k2/model.rs`
- `tests/k2.rs`
- `tests/k2_model.rs`

User-run validation:
- `cargo test --release --test k2 --test k2_model -- --nocapture`: 14 passed, 0 failed.
- Full `cargo test --release -- --nocapture`: K2 and other reported suites passed, but `tests/bpe.rs::train_encode_decode_roundtrip` failed at line 22 because actual vocabulary size was 272 and expected size was 300. Eight benchmark/diagnostic tests were ignored.

Treat the BPE assertion as a separate pre-existing/unrelated failure unless evidence demonstrates otherwise. Do not modify BPE code in this cycle.

The 67-feature representation is now implemented. However, `tests/k2.rs::encoding_permutation_roundtrip` verifies the encoder's representation transformation only. It does not run either neural model and therefore does not close proof-ledger claim R4.

## 2. Objective

Verify that the graph-level predictions of both implemented models are invariant under a consistent permutation of the 32 node slots:

1. CLN-0.
2. Looped Transformer.

The same graph and query represented with different slot labels must produce the same logit, within a documented floating-point tolerance.

This is an implementation property to test, not a theorem inferred from the presence of identity features.

## 3. Required transformation

Add a deterministic test helper that permutes an already encoded sample using a permutation `p` of `0..32`, where old slot `i` is moved to new slot `p[i]`.

For each old row `i`, construct the new row at `p[i]` as follows:

- For every adjacency column `j` in `0..31`, copy old feature `j` to new feature `p[j]`.
- For every identity feature `32+j`, copy it to new identity feature `32+p[j]`.
- Copy source, target and active flags (features 64, 65, 66) unchanged.
- Move the mask value from old slot `i` to new slot `p[i]`.

Use a nontrivial fixed permutation that moves active and inactive slots. Do not merely shuffle graph-internal IDs while leaving tensor slots unchanged.

## 4. Required tests

Add model-level tests in `tests/k2_model.rs`:

1. **CLN-0 invariance:** initialize one deterministic CLN-0 model, encode a deterministic valid graph, compute the original logit, transform the encoded tensor and mask with the helper above, and compute the transformed logit using the same model parameters. Assert equality within a justified tolerance.
2. **Looped-model invariance:** repeat the same check for the Looped model.
3. Include a graph with non-contiguous active slots and at least one directed edge; source and target must be valid and distinct.
4. Verify the helper itself preserves the number of active slots and consistently transforms adjacency, identity and query flags. Keep this helper test small and explicit.
5. Keep the existing finite-difference gradient tests and overfit test intact. Do not weaken their assertions.

If a model-level invariance test fails:
- identify whether the issue is in the transformation helper, attention/masking, readout, or model implementation;
- add a minimal regression test for the actual defect;
- make only the smallest correction necessary;
- explain whether the correction changes the frozen model definition.

Do not make the model invariant by sorting or canonicalizing node IDs unless the research source explicitly requires it. Do not add positional embeddings.

## 5. Scope restrictions

- Do not change the graph generator or label distribution.
- Do not change the 67-feature contract or `K2D1` format.
- Do not change optimizer, training schedule, model width/depth, or recurrence equations.
- Do not introduce new dependencies.
- Do not change BPE code or tests in this cycle.
- Do not begin the deep Transformer baseline or full pilot training.
- Do not claim R4 is proved by passing finite-difference tests; those validate gradients, not permutation invariance.

## 6. Validation

Run:

```bash
cargo test --release --test k2 --test k2_model -- --nocapture
cargo test --release -- --nocapture
```

Report exact output. The known BPE failure must be reported separately if it remains. Do not describe the full suite as passing while that failure remains.

## 7. Acceptance criteria

- Both CLN-0 and Looped model-level permutation tests pass on the same deterministic graph/query.
- The permutation helper transforms rows, adjacency columns, identity indices, flags and mask consistently.
- Existing K2 encoding, gradient and overfit tests remain intact and pass.
- No unrelated project areas are changed.
- Any implementation fix is minimal and explained.
- The known BPE failure is not hidden or conflated with K2 results.

## 8. Required Sarvam report

Return:
1. Summary.
2. Exact files changed.
3. Exact permutation transformation used.
4. Model-level invariance results and numerical differences.
5. Exact test commands and actual results.
6. Not tested.
7. Risks/open questions.
8. Commit SHA and branch.

**Next cycle is gated on the user's test output.**
