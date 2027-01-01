# Research workspace

This repository contains research records, evidence reviews, architecture proposals and implementation instructions for work built on `alphamax7/ffhq-diffusion-rs`.

## Active direction — reasoning research

The new programme is documented in [reasoning/](reasoning/README.md). Its goal is to develop and test reusable reasoning capabilities across mathematical, logical, algorithmic and structured tasks.

**Important:** `ffhq-diffusion-rs` is the implementation repository's name. It does not imply that the FFHQ image dataset is used by the project. Dataset choices must be based on inspected data, provenance and task relevance.

The R00 audit synthesis, architecture proposal, data/evaluation protocol, roadmap and completed R01 design package are in [reasoning/](reasoning/README.md). R01 has a task contract, design review and concrete benchmark proposal; it is awaiting explicit research-lead approval. No new implementation or training is authorized until that gate is accepted.

## Parallel workstreams

- GPU/framework infrastructure can be improved independently.
- Reasoning research defines representations, learning objectives, datasets, evaluation and acceptance criteria.
- Sarvam implements only explicitly approved, scoped tasks.

## Historical work — MicroMind / K2

The existing `findings.md`, `procedure.md`, `proof/`, `instructions/CYCLE_001.md` through `CYCLE_010.md`, and `cycle-010-evidence-review.md` preserve the previous narrow experiment on recurrent latent-state computation for directed graph reachability.

Cycle 010 was the final planned cycle. No confirmatory model training was completed, so no architectural advantage or general reasoning capability was established. These records remain historical evidence; the new reasoning programme does not restart that cycle sequence.

## Framework refactor history

The F00–F17 framework refactor sequence is exhausted. See [framework/PROGRESS.md](framework/PROGRESS.md). Do not create F18 or restart F00. The new reasoning programme is separate from that completed task sequence.
