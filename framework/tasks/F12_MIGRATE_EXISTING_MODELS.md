# F12 — Migrate Existing Models to the Framework

## Objective
Migrate existing model families incrementally onto reusable APIs.

## Order
1. Tiny MLP example.
2. LLM decoder components and model.
3. JEPA predictor/loss.
4. U-Net/diffusion.
5. K2 models (CLN-0, looped and deep).

## Rules
- Migrate one family at a time; do not mix unrelated migrations in one commit.
- Keep legacy implementation available as reference until output/gradient/checkpoint parity is demonstrated.
- Preserve public CLI flags and binary behavior.
- Preserve Cycle 010 K2 source, manifest, report and frozen protocol. Any K2 framework adapter must not alter historical experiment artifacts or imply that the general-reasoning model has been evaluated.
- For each family compare forward outputs, losses, gradients, optimizer updates and checkpoint round-trip.
- Record numerical tolerances and known nondeterminism.

## Acceptance
Each family has parity evidence and documented API usage. If a family cannot migrate safely, retain adapter and report blocker. Commit each family separately.
