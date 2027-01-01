# MicroMind Framework Refactor Programme

This programme converts `alphamax7/ffhq-diffusion-rs` into a reusable, modular neural-network framework with a PyTorch-like user experience while preserving its CUDA-driver/PTX backend and existing model behavior.

## Execution contract
- Execute exactly one numbered task per scheduled run, in ascending order.
- Before work, read `instructions/AI_EDITING.md`, this file, `framework/QUALITY_GATE.md`, `framework/PROGRESS.md`, and the current task file.
- Work only on the task named by the current pointer in `framework/PROGRESS.md`.
- Inspect the actual current repository state; never assume a prior task succeeded.
- Implement, test, document, commit, push, and independently verify that task before advancing the pointer.
- If any acceptance criterion fails or remains unverified, keep the same pointer and retry that task on the next scheduled run.
- If blocked, leave the pointer unchanged and report the exact blocker. Never skip a task.
- Do not run multiple tasks in one scheduled execution.
- Sarvam implements in `alphamax7/ffhq-diffusion-rs`; this repository contains instructions and progress only.

## Non-negotiable constraints
- Preserve existing K2/Cycle 010 code, artifacts, protocol, and test behavior. Do not modify frozen research evidence.
- Preserve existing diffusion, LLM, JEPA, BPE and sampling functionality during refactoring.
- No large rewrite, no speculative abstraction, no dependency addition without a written justification.
- Keep CUDA driver calls and PTX implementation details behind backend interfaces.
- Public APIs should be ergonomic and composable, but correctness and explicit ownership come first.
- Add compatibility adapters before migrating existing callers.
- Do not claim a test passed unless it was run and output inspected.
- Do not use benchmark improvements as a reason to accept numerical regressions.
- Never delete or weaken tests to make a migration pass.

## Target user experience
Aim for composable concepts analogous to PyTorch: Tensor, Device, DType, Shape/Strides, Module, Parameter, autograd, functional ops, layers, optimizers, datasets, dataloaders, losses, training utilities, checkpointing and serialization. These are design goals, not permission to mimic PyTorch internals unnecessarily.

## Sequence and quality gate
See `framework/PROGRESS.md` for the authoritative task pointer, `framework/tasks/README.md` for the task index, and `framework/QUALITY_GATE.md` for mandatory verification and retry rules. A task is not complete merely because code or a commit exists. The pointer advances only after every acceptance criterion is supported by evidence and the independent review passes.

## Completion definition
The programme is complete only when all tasks have evidence-backed acceptance results, existing applications still work, the public API is documented, and a final integration report lists remaining limitations. A green unit suite alone does not establish broad framework completeness.


## Final state (2027-01-01)

The original F00–F17 task sequence has been exhausted. The implementation repository's `research/framework/PROGRESS.md` and root `FRAMEWORK_FINAL_AUDIT.md` record the final evidence. F00–F11 and F13–F17 are VERIFIED; F12 is CLOSED with the two explicitly documented blocked-by-design model families. There is no current task and no F18.

Do not restart the sequence. The implementation task programme is finished, but formal programme acceptance remains pending reviewer/user evidence as required by F17. GPU-specific validation and the documented reasoning limitations remain open limitations, not implied successes. See `framework/PROGRESS.md` for the synchronized state.
