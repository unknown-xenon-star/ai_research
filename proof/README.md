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

Cycle 003's user-run symmetry checks passed for the tested deterministic permutation (encoder 0.00e0; CLN-0 0.00e0; Looped Transformer 5.96e-8). The CLN-0 tiny-batch overfit check failed (BCE 0.7137 to 0.6930 after 80 steps), so the cycle is not accepted. The full-suite BPE vocabulary mismatch (272 vs 300) remains a separately tracked failure. See the claim ledger and findings §16.

## Critical interpretation rule

Nothing here proves that CLN-0 is generally more intelligent or superior on arbitrary reasoning tasks. A positive conclusion from the first experiment is restricted to the tested graph distributions, task, models, and compute budget. A negative result is still informative if the generator, oracle, baselines, compute accounting, and statistical protocol pass their checks.
