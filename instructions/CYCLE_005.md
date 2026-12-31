# Cycle 005 — establish Looped Transformer tiny-batch learnability

**Status:** Ready for Sarvam  
**Target repository:** `alphamax7/ffhq-diffusion-rs`, branch `main`  
**Research source of truth:** findings.md, procedure.md, proof/claims-and-proof-status.md and prior cycle instructions.

## Objective

Verify that the Looped Transformer baseline can fit the same deterministic 16-example K2 batch after Cycle 004's shared four-round equivariant encoder change. Cycle 004 established CLN-0 tiny-batch fit; Looped currently has symmetry and gradient evidence but no tiny-batch fit evidence. Both recurrent models must be minimally learnable before a pilot or OOD experiment.

## Authority and scope

Sarvam may modify the entire FFHQ repository where needed. Preserve unrelated functionality where practical. Explain broad changes and test regressions. Do not weaken tests, alter labels, or change the graph task to obtain a pass.

## Required work

1. Inspect the existing CLN-0 tiny-batch test and Looped forward/backward/training path. Reuse the exact deterministic dataset construction, 16 samples, labels, graph encoding, slot mapping, and evaluation logic used by the CLN-0 test.
2. Add an equivalent `looped_can_overfit_a_tiny_batch` test. Use the existing model/training APIs and a deterministic initialization seed. The test must train the Looped model on the fixed batch and measure initial, best and final BCE.
3. Use a predeclared fit criterion: best BCE after 80 optimizer steps must be less than 85% of initial BCE, matching the CLN-0 test's relative reduction criterion. Keep the existing CLN-0 assertion unchanged. Do not skip either test or tune on test/OOD data.
4. Keep Cycle 004's shared encoder semantics and `enc_hops=4` in both model configurations. Do not give the two models different graph information or encoder definitions.
5. If Looped fails, diagnose before changing anything: inspect per-example logits/loss, encoder output spread, gradient norms and parameter update norms by group, optimizer/clipping path, and whether the test actually updates the intended parameters. Prefer a root-cause fix over changing learning rate or steps. Any justified training-default change must be applied consistently where the research protocol requires it and documented.
6. Preserve all current tests: K2 data, encoder equivariance, CLN-0 and Looped permutation invariance, both finite-difference checks, and CLN-0 tiny-batch fit.
7. Keep the BPE issue out of scope. Do not modify BPE to make the full suite green.

## Acceptance

- New Looped tiny-batch test passes with the stated 80-step / 15% relative reduction criterion.
- Existing CLN-0 tiny-batch test remains unchanged and passes.
- K2 data and all model symmetry/gradient tests pass.
- Both recurrent models use the same graph input semantics and `enc_hops`.
- Root cause and measurements are reported if any failure required a fix.
- No pilot, multi-seed or OOD training is started in this cycle.

## Commands for the user to run

```bash
cargo test --release --test k2 --test k2_model -- --nocapture
cargo test --release -- --nocapture
```

Report raw outputs. The known BPE round-trip mismatch (272 actual vocabulary entries vs 300 expected) remains separately visible and is not a Cycle 005 acceptance failure.

## Sarvam report

Include:
1. Commit SHA and branch.
2. Exact files changed.
3. Exact test/batch/seed/config used by the new Looped fit test.
4. Initial, best and final BCE, number of optimizer steps.
5. Gradient and update diagnostics if the test initially failed.
6. Confirmation that the CLN-0 test and symmetry/finite-difference tests were preserved.
7. Commands run and actual results.
8. Untested risks.

**Gate:** Cycle 005 is not accepted until the user supplies post-pull Rust test output showing both tiny-batch fit tests pass.
