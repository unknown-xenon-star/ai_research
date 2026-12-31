# Cycle 004 — Restore CLN-0 learnability after the equivariant encoder change

**Status:** Ready for Sarvam  
**Target repository:** `alphamax7/ffhq-diffusion-rs`, branch `main`  
**Research source of truth:** `findings.md`, `procedure.md`, `proof/claims-and-proof-status.md`, and the preceding cycle instructions  
**Primary objective:** diagnose and fix the CLN-0 tiny-batch optimization regression introduced during Cycle 003, without undoing permutation equivariance or weakening the test.

## 1. Evidence from the user's machine

The user ran the release tests after Cycle 003.

### K2 data tests
- 11 passed, 0 failed.

### K2 model tests
- 6 passed, 1 failed.
- Encoder equivariance: worst absolute difference **0.00e0**.
- CLN-0 permutation invariance: logits **0.430693 vs 0.430693**, difference **0.00e0**.
- Looped Transformer permutation invariance: difference **5.96e-8**.
- Looped gradient finite difference: worst absolute difference **9.89e-5**.
- CLN-0 gradient finite difference: worst absolute difference **8.14e-6**.
- CLN-0 tiny-batch overfit failed: loss **0.7137 → best 0.6930** after 80 steps. Existing assertion requires best loss < 85% of first loss.

### Full suite
- Library unit tests: 12/12 passed.
- Attention test: 1/1 passed; forward/backward numerical checks passed.
- Bench tests: 8 ignored.
- BPE: 1/2 passed; known `train_encode_decode_roundtrip` failure persists, actual vocabulary 272 vs expected 300.
- No evidence from this run that the BPE failure is caused by Cycle 003. Keep it separate.

## 2. Interpretation

Cycle 003 appears to have corrected the tested symmetry defect: both model logits are invariant to the tested node-slot permutation, and the shared encoder is equivariant to numerical precision.

However, Cycle 003 is **not accepted** because CLN-0 no longer fits the existing deterministic 16-sample training batch. This is an optimization/capacity regression until diagnosed; it is not evidence about OOD generalization or the research hypothesis.

The finite-difference test confirms local derivative consistency for sampled parameters, but it does not establish that gradients have useful magnitudes, that all paths are trained effectively, or that the optimizer can fit the batch.

Do not infer the cause from the loss alone. Investigate the actual forward activations, per-example outputs/losses, gradient magnitudes, parameter updates and training dynamics.

## 3. Authority and edit scope

Sarvam is authorized to modify **the entire FFHQ repository** when needed to achieve this objective. Do not artificially restrict the work to the files mentioned in previous cycles. Sarvam may restructure or rewrite relevant implementation, training, optimizer, tests or documentation components when justified.

Preserve unrelated functionality where practical. Explain any broader change and run appropriate regression tests. Do not change the research task or dataset labels to make the test easier.

## 4. Required investigation

Reproduce the deterministic failing test and inspect the complete CLN-0 training path. At minimum:

1. **Trace the learning signal**
   - Record initial and final logits and per-example BCE losses for the 16 samples.
   - Report prediction distribution and whether the model is collapsing to a near-constant logit.
   - Measure gradient norms by parameter group: graph encoder, latent parameters, cross-attention, self-attention, MLP and decoder.
   - Measure actual parameter-update norms by group over representative steps.
   - Check for non-finite values, near-zero gradients, saturated activations or pathological scale differences.

2. **Audit the new encoder and its interaction with CLN-0**
   - Verify source/target/active flags and directed adjacency are consumed correctly.
   - Verify active and inactive slots are handled consistently through encoding, attention masks and readout.
   - Check whether inactive slots produce nonzero encoder states and, if so, whether they can influence attention or recurrent updates in a way inconsistent with the intended mask semantics.
   - Inspect encoder output scale/variance and its compatibility with latent initialization and cross-attention.
   - Verify backward propagation reaches every trainable encoder parameter and all intended paths.

3. **Audit optimization**
   - Check the exact batch loss reduction, gradient clipping, AdamW step, bias correction, and step counter.
   - Confirm clipping is applied to the intended aggregate gradient and not unintentionally suppressing all useful updates.
   - Check learning-rate scale and initialization compatibility after the encoder architecture change.
   - Do not silently tune the test or use test-specific behavior in production training.

4. **Use controlled comparisons**
   - Compare the new encoder with a minimal diagnostic/reference configuration if useful, while keeping the required production model permutation-equivariant.
   - Isolate whether the failure is caused by encoder representation/scale, mask handling, gradient flow, optimizer integration, or insufficient optimization steps.
   - If a hyperparameter adjustment is genuinely required, justify it with a controlled comparison and keep training behavior consistent between the CLN-0 and Looped baselines where the protocol requires it.

## 5. Required fix and invariants

Fix the underlying cause so the existing deterministic CLN-0 tiny-batch overfit test passes.

Non-negotiable:
- Keep the encoder permutation-equivariant by construction.
- Keep CLN-0 and Looped Transformer on the same graph information and compatible shared encoder semantics.
- Keep both model-level permutation-invariance tests.
- Keep finite-difference gradient tests.
- Keep the existing tiny-batch overfit assertion; **do not weaken the threshold, remove the test, skip it, or alter the batch/labels/seeds merely to pass**.
- Do not reintroduce absolute node-slot embeddings or position-specific adjacency-coordinate weights.
- Do not change graph generation, labels, split definitions, or the K2D1 on-disk format.
- Do not modify BPE as part of this cycle.
- Do not start full pilot or multi-seed research training.

A change to architecture or training defaults is acceptable only if the investigation demonstrates it is needed and the implications for fair CLN-0/Looped comparison are documented.

## 6. Validation

Run on the implementation environment:

```bash
cargo test --release --test k2 --test k2_model -- --nocapture
cargo test --release -- --nocapture
```

The user will rerun these exact commands. Report actual outputs without paraphrasing failures as successes. The BPE vocabulary mismatch is a separately tracked failure and must remain visible if it persists.

## 7. Acceptance criteria

- CLN-0 tiny-batch overfit test passes with its original assertion unchanged.
- Encoder equivariance remains within the existing tolerance.
- CLN-0 and Looped permutation invariance remain within tolerance.
- Both gradient finite-difference tests pass.
- K2 graph/data tests pass.
- The cause of the regression is identified with measurements, not guessed.
- Any training/default changes are justified and their effect on the baseline comparison is stated.
- No unsupported claims about generalization or architectural superiority are made.

## 8. Required Sarvam report

1. Root cause, with measured evidence.
2. Chosen fix and why it addresses the cause.
3. Exact files changed (the whole repository is in scope, but list all changed paths).
4. Any API, architecture, initialization or optimizer changes.
5. Before/after learning diagnostics, including loss and useful gradient/update measurements.
6. Exact test commands and results.
7. Not tested and remaining risks.
8. Commit SHA and branch.

**Gate:** Cycle 004 is not accepted until the user supplies the post-fix test output and the overfit regression is resolved.
