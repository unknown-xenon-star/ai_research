# R00 — Audit Synthesis and Research Implications

**Audited implementation revision:** `8e0d5045cda176b5c3b45a132ac4c995b265c8ff`
**Audit source:** `R00_framework_audit.md`, supplied 2027-01-01.
**Status:** Research interpretation; not a new implementation audit.

## 1. Executive decision

Do not scale the previous reasoning models or immediately commit to a new network topology. The highest-priority research change is to align the task representation, training signal and evaluation with the intended capability.

The old experiments mostly trained answer-slot prediction. The reasoning corpus already carries verified traces, but the model loss did not supervise those steps. This leaves the model without a direct learning signal for the process we want it to acquire.

The next programme should therefore establish a trace-aware, state-transition formulation and test it against strong non-neural and neural controls before adding architectural complexity.

## 2. What the audit establishes

### Framework

The implementation contains a 13-layer host framework with core, backend, kernels, tensor, functional operations, autograd, neural-network modules, optimizers, data, training, checkpointing, models, reasoning, reasoning architecture and scaling.

Reusable foundations include:
- validated shapes, typed errors and explicit tensor storage;
- explicit autograd tape;
- module/parameter traversal and state loading;
- host reference operations and existing CUDA/PTX kernel registry;
- optimizer, trainer, checkpoint and deterministic data abstractions;
- exact reasoning oracles, trace checks, leakage checks and statistical evaluation utilities.

The audit reports 504 passed, 0 failed and 9 ignored from a recorded CPU run. These are repository-recorded results, not tests rerun during R00. The audit environment did not have a Rust toolchain or GPU.

### Framework constraints

The current new framework path is host-only, f32-only and contiguous-only. Device storage is borrowed; parameters and buffers reject device storage; functional operations reject device tensors; autograd, optimizer, trainer and checkpoint execution remain host-oriented. The legacy CUDA/PTX stack exists, but the bridge to the new framework is incomplete.

The user is independently improving GPU infrastructure. This research plan therefore treats GPU integration as a parallel workstream rather than making it the first reasoning milestone.

### Data

The repository contains no training dataset. FFHQ64 images, TinyStories text and K2 graphs are generated locally by tools; two binary files are test fixtures. The audit does not establish the contents or quality of any locally generated corpus.

The reasoning generator/oracle coverage is two of nine schema domains:
- arithmetic: sum, product, nested arithmetic and exact division;
- linear equations: integer, rational and negative roots.

The generated corpus has 1,400 records from `corpus::generate(200)`, with reported split and duplicate checks. The records contain verified traces, but the previous reasoning loss did not train on those traces.

### Prior reasoning evidence

- K2 Cycle 010: tests and audit tooling were reported, but no model seeds were trained. The statistics tool returned empty seed lists and `NOT SUPPORTED`. This is absence of confirmatory model evidence, not proof that the architectures work or fail.
- F14: answer exact match on the reported held-out set was 0.000 for the baseline and 0.036 for the hybrid; train exact match was 0.604 and 0.491 respectively.
- F15: increasing data volume from 24 to 192 examples did not produce held-out exact-match improvement; width sweeps were also effectively zero.
- The old reasoning model predicted answer slots rather than intermediate steps. It had no step-accuracy metric.

The evidence supports a narrow conclusion: the tested configurations and supervision did not generalize on those benchmarks. It does not justify a universal conclusion about neural reasoning, recurrence or scaling.

## 3. Main diagnosis

The failure should not be reduced to “model too small” or “dataset too small”. At least four confounds remain:

1. **Objective mismatch:** the desired behaviour is multi-step reasoning, but the model was supervised mainly on final answers.
2. **Representation mismatch:** canonical text and answer slots may not expose typed mathematical structure, variable binding, state changes or operation semantics.
3. **Coverage mismatch:** only two reasoning domains have generators and oracles; broad domain claims cannot be tested with that coverage.
4. **Evaluation mismatch:** template-held-out exact match is useful but insufficient by itself to distinguish memorization, compositional transfer, numerical extrapolation and strategy transfer.

These are hypotheses to investigate, not proven sole causes.

## 4. Architecture implications

Keep the existing framework layers and reuse their contracts. Do not rewrite the framework. The proposed reasoning system should be a model/task layer above reusable tensors, modules, autograd, data and training.

Prioritize:
1. typed problem/state representations;
2. explicit action and transition semantics;
3. verified, potentially non-unique solution traces;
4. a trace-aware training objective;
5. held-out structural and compositional evaluation;
6. architecture ablations only after a baseline can learn the training distribution.

A symbolic executor and verifier can ensure exact arithmetic and transition validity. However, benchmark design must prevent the executor from doing all the reasoning while the neural model merely formats the answer.

## 5. Audit recommendations not adopted automatically

The audit ranks owned device storage and device dispatch as the first framework changes. Those are sensible GPU engineering priorities, but they are not prerequisites for deciding the reasoning representation or validating a CPU reference implementation.

The audit also suggests wiring BPE and adding `Target::Steps`. Do not assume BPE is the right representation for mathematical reasoning. A typed structured target may be more appropriate than token-only targets. First define the trace schema and required supervision; then decide how to serialize and batch it.

Similarly, adding a generic `Target::Steps` directly to the existing framework may be premature. The reasoning programme should specify task-level trace semantics first, then map them onto the data API.

## 6. R00 exit decision

R00 is complete as a document-based audit synthesis. It does not authorize code changes.

The next design gate is to agree on:
- the first narrow capability to test;
- a typed state/action/trace contract;
- a minimal baseline and symbolic controls;
- split rules that test structural composition, not only new numeric values;
- an objective that trains intermediate decisions and final correctness;
- an acceptance protocol with independent verification and multiple seeds.

The first experiment should be small enough to debug, but designed so that success cannot be explained by memorizing surface templates.
