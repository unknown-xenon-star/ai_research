# F17 — Final Integration Audit

## Objective
Audit the completed framework and its applications; no feature expansion unless fixing a release-blocking defect.

## Verify
- Module boundaries and public API stability.
- Tensor/device/dtype/shape invariants.
- Autograd correctness and finite differences.
- Parameter naming/tied weights/state traversal.
- Functional op parity and kernel coverage.
- Optimizer/scheduler correctness.
- Dataset determinism and split isolation.
- Trainer resume/reproducibility.
- Checkpoint compatibility/corruption handling.
- LLM, JEPA, U-Net/diffusion and K2 behavior.
- Math/reasoning generator correctness and benchmark isolation.
- GPU memory behavior, resource estimator and performance.
- Full test suite, targeted GPU suite and documented skips.

## Deliverables
Create `FRAMEWORK_FINAL_AUDIT.md` with evidence, exact HEAD, test commands/results, benchmark hardware, unsupported capabilities, unresolved defects, safety of unsafe FFI, and recommendation for next research work.

## Acceptance
No unreported regression; all critical failures fixed or explicitly block release. Do not label the framework production-ready without evidence. Mark programme complete only after reviewer/user evidence is available.
