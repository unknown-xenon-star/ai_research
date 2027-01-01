# I3 — Continuously Expandable Neural Network Research

I3 investigates neural networks that can increase their trainable capacity during learning through controlled, evidence-triggered architectural expansion.

## Research documents

- [Research programme](RESEARCH_PROGRAMME.md) — motivation, literature foundations, hypotheses, candidate architectures, growth controller, expansion/retention methods, experimental milestones, baselines, metrics, risks, and references.

## Current status

**Research only.** No I3 implementation, trained model, measured parameter count, or benchmark result is claimed.

## Core principle

I3 must not grow merely to become larger. Every expansion must be justified by evidence that the current model has a persistent capacity limitation, preserve prior capabilities as far as possible, and demonstrate measurable improvement against fixed-size and equal-compute baselines.

## Immediate next milestone

I3-00: complete the literature/design comparison and select a minimal growth sandbox. Do not start large-scale implementation before the first controlled growth experiment is specified.
