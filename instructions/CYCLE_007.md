# Cycle 007 — validated inference-cost accounting for all three K2 models

**Status:** Ready for Sarvam  
**Target repository:** `alphamax7/ffhq-diffusion-rs`, branch `main`  
**Research repository state:** Cycle 006 implementation accepted for its narrow sanity gate  
**Research question:** Does recurrent latent-state computation improve OOD directed reachability compared with recurrent full-sequence computation at matched inference FLOPs?

## Context

All three model families are now implemented:
- CLN-0: compact latent state, recurrent update.
- Looped Transformer: full node sequence, shared recurrent block.
- Deep Transformer: full node sequence, independent non-recurrent blocks.

Cycle 006 passed user-run K2 tests (data 11/11, model 12/12). This is not evidence of OOD performance or model superiority. The Deep test configuration has 42,145 parameters, while CLN-0 and Looped have different parameter counts. No inference-FLOP counter currently exists. Parameter matching and equal layer/cycle counts are not compute matching.

## Objective

Implement trustworthy, reproducible inference operation accounting for the complete forward pass of CLN-0, Looped, and Deep. The counter must support selecting configurations whose inference FLOPs per example are within the predeclared 2% tolerance. Do not start pilot or OOD training in this cycle.

Sarvam may edit the entire FFHQ repository where justified. Preserve unrelated functionality where practical; explain broad changes and do not weaken tests.

## Required accounting contract

1. Define a single documented convention:
   - 1 multiply-accumulate (MAC) = 2 FLOPs.
   - Count all matrix/vector products in the actual forward implementation.
   - Separately report non-MAC arithmetic if practical; otherwise state explicitly what is excluded (e.g. additions, bias, normalization, SiLU, softmax, masking, comparisons, memory movement).
   - State whether counts are analytical dense-operation counts or actual executed-operation counts. Do not mix conventions between models.
2. Include every forward component:
   - shared four-hop graph encoder, including feature projection and each adjacency/message aggregation round;
   - CLN-0 latent initialization and all input cross-attention, latent self-attention, MLP and decoder operations for every recurrent cycle;
   - Looped full-sequence attention, projections and MLP for every shared-block application/cycle;
   - every independently parameterized Deep Transformer block;
   - masked readout and classifier/head.
3. Count attention correctly:
   - Q/K/V and output projections;
   - query-key score products and attention-value products;
   - all heads and actual query/key sequence dimensions;
   - respect the implementation's key-mask semantics.
4. Include exact model configuration and sequence dimensions in each result. Count per example (batch size 1) first. If a batch-level count is offered, document it separately.
5. Report parameter count separately from inference MACs/FLOPs. Never use parameter count as a FLOP proxy.
6. For adjacency aggregation, inspect the actual implementation. If it loops only over present edges, distinguish edge-dependent executed work from dense worst-case work. Choose one primary convention suitable for fair comparisons and provide the other as an optional bound if useful.
7. The counter must not inspect labels, training state, gradients, optimizer state or target reachability. It is inference-only.
8. Document any operation whose cost depends on graph edge count or active node count. Report the assumptions used for the primary comparison (e.g. fixed 32 slots, actual active-node count, and edge count).

## Required API and tests

Implement an API or CLI that can report, for each architecture/configuration:
- model name;
- full configuration (slots, d, heads, K/cycles/layers, d_ff, encoder hops, and any other relevant field);
- parameter count;
- encoder MACs;
- architecture-specific MACs;
- readout/head MACs;
- total MACs and FLOPs per example;
- explicit excluded-operation note and counting convention.

Add tests that:
- verify each model's count is deterministic and nonzero;
- verify total = encoder + architecture-specific + readout/head components;
- verify FLOPs = 2 × MACs under the chosen convention;
- verify expected scaling with depth/cycles (e.g. increasing Looped cycles or Deep layers increases the corresponding cost by the independently derived per-block amount);
- verify encoder cost changes as expected with slots/hops and, if edge-dependent, edge count;
- verify tiny hand-calculated configurations against the implementation;
- ensure the three models are counted with the same convention and dimensions.

Do not add approximate constants without tracing them to the actual forward code. Provide the derivation in documentation.

## Independent cross-check

For at least one small configuration per model family, independently calculate the operation count from the equations/source and compare it to the counter. Record any discrepancy and resolve it. A second implementation is preferred but not mandatory if a hand calculation is clear and reproducible.

## Configuration selection support

Provide a deterministic way to enumerate candidate configurations and select triples (CLN-0, Looped, Deep) whose total inference FLOPs are within 2% of a chosen common budget. This cycle may implement a small script/CLI or document an explicit search procedure, but:
- do not use test data or test metrics;
- do not select based on model performance;
- report parameter counts alongside costs;
- retain the complete list of considered candidate configurations and the selected triple;
- if no suitable triple exists, report that honestly rather than silently relaxing the tolerance.

Validation-only model-performance tuning and final budget choice are a later gate. Cycle 007 only makes cost accounting trustworthy and exposes the search space.

## Preserve existing behavior

- Keep K2 data encoding, labels, generator and splits unchanged.
- Keep all three model forward/backward implementations unchanged unless a bug is proven and separately explained.
- Keep existing K2 symmetry, finite-difference, parameter round-trip and tiny-batch-fit tests passing.
- Keep the BPE vocabulary mismatch out of scope; do not change BPE tests or implementation in this cycle.
- Do not launch full training, pilot, OOD evaluation, or test-set evaluation.

## Acceptance criteria

Cycle 007 is accepted only when:
1. all three model families have complete inference accounting under one convention;
2. encoder, architecture and readout/head costs are included;
3. hand calculations/independent cross-checks agree with the implementation;
4. scaling and decomposition tests pass;
5. configuration/parameter counts are reported separately;
6. candidate matching within 2% is reproducible or a lack of feasible triples is documented;
7. existing K2 tests pass and no unrelated regressions are introduced;
8. documentation explains assumptions and exclusions precisely.

## Commands for user validation

Sarvam should provide exact commands. At minimum:

```bash
cargo test --release --test k2 --test k2_model -- --nocapture
cargo test --release -- --nocapture
```

Add the new cost-accounting test target/command if separate.

## Sarvam report

Include:
1. Commit SHA and parent.
2. Files changed and rationale.
3. Exact operation-count convention and all exclusions.
4. Equations/derivation for encoder and each model family.
5. Example reports for one common configuration and one tiny hand-checkable configuration per family.
6. Independent cross-check calculations and discrepancies.
7. Candidate configuration search space and any matched triples within 2%.
8. Raw tests and regressions.
9. Any remaining assumptions or uncounted operations.

**Gate:** Do not begin the three-way pilot until this accounting gate is reviewed and accepted.