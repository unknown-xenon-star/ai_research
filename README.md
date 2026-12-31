# MicroMind

Research prototype for testing whether recurrent latent-state computation improves
out-of-distribution directed graph reachability at matched inference FLOPs.

## Current status

**Cycle 010 status (2026-12-31):** all three K2 model families, audit tooling,
matched dense-equivalent MAC accounting, and final manifest/pipeline code are present
in the FFHQ implementation. The pasted Windows output reports 70/70 targeted K2 tests
passing, but it predates the latest observed FFHQ main commit. The audit reports
within-split relabelled duplicates, and the statistics script found zero trained seeds
for all three families. No confirmatory model result or architectural advantage has
been demonstrated. See [Cycle 010 evidence review](cycle-010-evidence-review.md).

Cycle 010 is the final planned cycle; no Cycle 011 is planned.

## Setup

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# Linux/macOS: source .venv/bin/activate
python -m pip install -e .
python -m unittest discover -s tests -v
```

## Representation

Each of 32 slots contains 32 adjacency values, a 32-dimensional one-hot node
identity, and source/target/active flags (67 values total). Active node identities
are sampled across all slots. Inactive slots have no active flag.

The identity vector is essential: adjacency column j refers to node identity j.
Without an explicit row-to-node association, a token collection can lose graph
structure when token order is not otherwise meaningful.

See [findings.md](findings.md), [procedure.md](procedure.md), and
[proof/claims-and-proof-status.md](proof/claims-and-proof-status.md).
