# MicroMind

Research prototype for testing whether recurrent latent-state computation improves
out-of-distribution directed graph reachability at matched inference FLOPs.

## Current status

**Implementation milestone 1:** graph oracle, constrained graph generation, and
identity-preserving fixed-slot encoding have been added. Neural models and
empirical results have not yet been implemented.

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
