# Proof and Evidence Dossier

This directory records what the CLN-0 experiment relies on, what follows mathematically from definitions, what prior literature supports, and what must be tested empirically.

## Scope

Research question: Does recurrent latent-state computation improve out-of-distribution directed-graph reachability compared with recurrent full-sequence computation at matched inference FLOPs?

First cut:
- CLN-0: latent state with a shared recurrent update.
- Looped Transformer: shared recurrent full-sequence update.
- Deep Transformer: conventional non-recurrent full-sequence baseline.
- Procedural directed-reachability generator.
- Deterministic BFS oracle.

## Dossier map

| File | Purpose |
|---|---|
| [claims-and-proof-status.md](claims-and-proof-status.md) | Claim ledger: proved, literature-supported, empirical |
| [graph-task-and-oracle.md](graph-task-and-oracle.md) | Reachability definition, BFS correctness, complexity, exact path-length construction |
| [degree-preserving-negatives.md](degree-preserving-negatives.md) | Directed edge-swap invariant and hard-negative validation |
| [representation-and-models.md](representation-and-models.md) | Node permutation symmetry, architecture rationale, baseline fairness |
| [compute-and-statistics.md](compute-and-statistics.md) | FLOP accounting, matched-compute protocol, uncertainty |
| [references.md](references.md) | Primary literature and implementation references |

## Evidence labels

- **PROVED** — follows from an explicit definition and stated assumptions; a proof is included.
- **LITERATURE** — supported by a cited paper or authoritative implementation, but not a theorem about CLN-0.
- **IMPLEMENTATION-TESTED** — an identified implementation passed a specified finite test; this is not a universal mathematical proof.
- **TEST REQUIRED** — must be verified by unit tests, numerical checks, or controlled experiments.
- **FAILED TEST** — a required implementation check did not pass.
- **OPEN** — unresolved design choice; do not present as established.

## Latest implementation status (2026-12-31)

Cycle 004 and Cycle 005 are accepted against their implementation gates. Post-pull user-run release tests: K2 data 11/11; K2 model 8/8; CLN-0 tiny-batch BCE 0.6969 → 0.3392 and Looped BCE 0.7036 → 0.1035 in 80 steps; encoder equivariance 0.00e0; CLN-0/Looped permutation differences 7.45e-8/4.47e-8; both finite-difference checks passed. Full suite: library 12/12 and attention 1/1 passed, eight benchmarks ignored; separate BPE mismatch (272 vs 300) remains. No OOD, multi-seed or matched-FLOP evidence exists. Both recurrent models pass tiny-batch fit checks. The Deep Transformer baseline remains unimplemented (Cycle 006). See claim ledger and findings §§17–19.

## Critical interpretation rule

Nothing here proves that CLN-0 is generally more intelligent or superior on arbitrary reasoning tasks. A positive conclusion from the first experiment is restricted to the tested graph distributions, task, models, and compute budget. A negative result is still informative if the generator, oracle, baselines, compute accounting, and statistical protocol pass their checks.

## Cycle 006 update

The Deep Transformer baseline is now implemented and passes the user-run K2 sanity suite (K2 data 11/11; K2 model 12/12). The tested model is non-recurrent with independently parameterized blocks, uses the shared four-hop equivariant encoder, and passes the tested symmetry, finite-difference, parameter-roundtrip, and tiny-batch-fit checks. The tiny-batch loss reduction (0.6925 → 0.0090) is only an implementation sanity check.

All three model families now exist. **The experiment is not ready for a fair pilot:** inference-FLOP accounting is absent, so no matched-compute configurations can yet be selected. Do not infer model superiority from parameter counts or tiny-batch loss.

## Cycle 007 status

The three models now have a tested analytical cost estimator and a matched candidate. User-run K2 cost tests pass 7/7. The selected candidate reports 755,216 MACs/example for each architecture.

The current encoder term is a dense upper bound: actual source code skips absent adjacency edges and zero-valued flags. Treat totals as dense-equivalent estimates, not exact executed inference FLOPs. The shared encoder configuration makes architecture-specific matching useful, but final compute acceptance requires explicit graph-dependent cost treatment, corrected search bounds (Deep layers max 16), and reproducible candidate-count/output reporting.


## Cycle 010 evidence status

The current user-supplied Windows log reports 70/70 targeted K2 tests passing, but it predates the latest FFHQ main revision observed during review. The audit reports zero cross-split duplicate reports and zero BFS/regeneration mismatches, while also reporting within-split relabelled duplicates. The statistics tool finds no trained seeds or paired predictions for any model. Therefore the implementation evidence is limited and the empirical hypothesis remains untested. See [cycle-010-evidence-review.md](../cycle-010-evidence-review.md). No Cycle 011 is planned.
