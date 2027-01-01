# Reasoning Research Programme

**Status:** Strategic redesign in progress; existing R02 task is PAUSED pending revision. R01 remains an approved narrow benchmark, not the programme objective. No new implementation or training is authorized by the redesign.
**Purpose:** Develop and test reusable reasoning capabilities across mathematical, logical, algorithmic and structured problem-solving tasks.
**Implementation substrate:** `alphamax7/ffhq-diffusion-rs` (repository name only; it does not specify a dataset).
**Research record:** This directory. The historical MicroMind/K2 experiment remains in the repository's existing files and is not the new programme's scope.

## Objective

Build a system that can represent a problem, select and execute useful reasoning operations, maintain intermediate state, detect and correct errors, and transfer learned procedures to problem structures not seen during training.

Success is not defined as fitting generated examples or producing plausible explanations. It requires independently verified solutions on frozen, structurally held-out tests, with reproducible results and controls that establish what the learned model contributes.

## Current position\n\nThe programme is being redesigned around a shared multi-domain reasoning controller. The general architecture document now governs the strategic direction. Do not send the existing R02 implementation task to Sarvam until it is revised to make R01 a bounded interface/verification microbenchmark and align with the multi-domain plan.\n\n

The R00 audit found a substantial reusable host framework and a separate legacy CUDA/PTX stack. The reasoning experiments do not establish a positive or negative architectural result: the K2 confirmatory run had no trained seeds, while F14/F15 answer-only models did not generalize. The F13 corpus has verified traces but only arithmetic and linear-equation generators/oracles.

See:
- [Audit synthesis](AUDIT_SYNTHESIS.md)
- [General reasoning architecture and research direction](GENERAL_REASONING_ARCHITECTURE.md)\n- [Architecture proposal](ARCHITECTURE_PROPOSAL.md)
- [Data and evaluation protocol](DATA_AND_EVALUATION.md)
- [Roadmap and gates](ROADMAP.md)
- [R01 task contract](R01_TASK_CONTRACT_DRAFT.md)
- [R01 design review](R01_DESIGN_REVIEW.md)
- [R01 benchmark specification](R01_BENCHMARK_SPEC.md)
- [R02 implementation task](R02_IMPLEMENTATION_TASK.md)

## Workstream separation

| Workstream | Owner | Scope |
|---|---|---|
| GPU/framework infrastructure | User + implementation agent | Device ownership, dispatch, parity, memory and performance |
| Reasoning research | ChatGPT research lead | Problem representation, architecture hypotheses, data, supervision, evaluation and review |
| Implementation | Sarvam | Only after a written, approved implementation task exists |

GPU progress is useful but is not a prerequisite for research design, dataset generation, CPU reference tests or small-scale experiments. Do not block the reasoning programme on GPU work; do not claim GPU validation until it is actually run.

## Non-goals at this stage

- No immediate large model or fixed parameter target.
- No assumption that CLN-0, a Transformer, recurrence, latent slots or a neural-symbolic design is the winner.
- No assumption that any named dataset is present or appropriate based on the repository name.
- No migration of the legacy U-Net, LLM or K2 experiment as part of the reasoning programme.
- No neural implementation or training until R02 is independently reviewed and accepted. R02 may generate and freeze the approved R01 datasets and verification artifacts.

## Core principle

**The model must learn reusable problem-solving behaviour; deterministic tools may provide exact execution and verification, but must not silently solve the benchmark on the model's behalf.**
