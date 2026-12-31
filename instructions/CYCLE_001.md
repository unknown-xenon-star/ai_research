# Cycle 001 — Restore the canonical node-identity encoding

**Status:** Ready for Sarvam  
**Target repository:** `alphamax7/ffhq-diffusion-rs`  
**Target branch:** `main`  
**Research source of truth:** `findings.md`, `procedure.md`, and `proof/claims-and-proof-status.md` in this repository  
**Scope:** K2 graph input representation only. Do not begin new architecture work in this cycle.

## 1. Evidence reviewed

Latest relevant `ffhq` commits include:

- `396a25a`: graph generator, BFS oracle, compact data interface.
- `0ddb56d`: CLN-0 host reference and training path.
- `f917173`: CLN-0 backward fixes found by finite differences.
- `a5dc461`: looped Transformer baseline and finite-difference test.
- `4b476f1`: CLI argument and overfit-test fixes.
- `e3a389e`: handoff-loop documentation.

Current `ffhq` implementation inspected:

- `src/k2/data.rs` encodes 32 adjacency bits + source/target/active flags = **35 features**.
- `src/k2/data.rs::encode` puts active nodes in slots `0..n`.
- `src/k2/model.rs` default CLN-0 config uses `features: 35`.
- `tests/k2.rs` asserts the 35-feature encoding and contiguous active mask.
- `tests/k2_model.rs` uses 35 features in the overfit test.
- `k2/README.md` documents the same 35-feature representation.

This conflicts with the approved research representation in the `ai_research` root README and proof ledger: **32 adjacency features + 32 explicit one-hot node-identity features + source/target/active flags = 67 features per token**, with active node identities assignable across all 32 slots.

The missing row-to-node identity is a correctness issue for an unordered attention token collection: adjacency column (j) names node (j), but a token does not explicitly say which node owns its outgoing adjacency row. Randomly permuting graph IDs does not repair this if the model receives no corresponding row identity feature.

No user-run test report was supplied for this cycle. Do not infer that current tests pass or fail on the user's machine.

## 2. Objective

Make the K2 data representation in `ffhq` match the frozen 67-feature contract, and prove the mapping is internally consistent. Do not change the graph-generation distribution, model equations, optimizer, or research hypothesis.

## 3. Required implementation

### 3.1 Canonical feature layout

For each of 32 token slots, use exactly 67 features:

| Feature indices | Meaning |
|---|---|
| `0..31` | outgoing adjacency bits, indexed by destination slot |
| `32..63` | one-hot identity of the node owning this row |
| `64` | source flag |
| `65` | target flag |
| `66` | active flag |

Inactive slots must have a zero feature row and mask value 0. Active slots must have mask value 1 and exactly one identity bit set.

### 3.2 Explicit and consistent slot mapping

- A sample's graph-internal node IDs may remain `0..n-1`; do not unnecessarily rewrite the graph oracle or generator.
- Encoding must accept or construct an explicit one-to-one mapping from each active graph node ID to one of the 32 tensor slots.
- Active nodes must be able to occupy arbitrary slots across all 32, not only the first `n`.
- Use the **same mapping** for adjacency row ownership, adjacency destination columns, source flag, target flag, identity one-hot, and active mask.
- Reject invalid mappings: wrong length, duplicate slots, or slots outside `0..31`.
- Make mapping generation reproducible through an explicit RNG/seed. Do not use ambient nondeterministic randomness.
- Preserve the existing compact on-disk `K2D1` graph format if possible; a slot mapping is an encoding choice, not a change to the graph's mathematical data. If a file-format change is genuinely necessary, stop and explain why before making it.

A clean interface is an encoder that accepts a validated `node_to_slot` mapping, plus a small helper that generates such a mapping from the existing RNG. Keep the API minimal and update all call sites.

### 3.3 Model and documentation consistency

- Update all K2 model configurations and training paths to use 67 input features.
- Search all K2 source, binaries, and tests for hard-coded `35` or old feature offsets; update only occurrences that describe the input representation.
- Update `k2/README.md` and relevant code comments to document the 67-feature layout and mapping.
- Do not change unrelated FFHQ/DDPM/LLM code or documentation.

## 4. Required regression tests

Add/update tests that demonstrate:

1. **Shape:** encoded tensor is exactly `32 * 67`; mask is length 32.
2. **Identity:** every active token has exactly one identity bit, and it identifies the slot owning that token's outgoing row.
3. **Non-contiguous slots:** use a deliberately scattered mapping (for example, active nodes mapped to slots `[2, 7, 13]`) and verify the active mask and all feature locations.
4. **Adjacency consistency:** for every graph edge `u -> v`, the encoded row at `node_to_slot[u]` has adjacency bit `node_to_slot[v]` set; unrelated bits remain unset.
5. **Query consistency:** source and target flags follow the mapping, including when source/target are not in the first `n` slots.
6. **Padding:** inactive rows are all zero and have mask value 0.
7. **Mapping validation:** duplicate/out-of-range/wrong-length mappings fail clearly.
8. **Permutation/round-trip property:** consistently relabeling graph nodes and transforming the mapping preserves the represented graph and query. Test the actual encoded representation, not only the BFS label.
9. **Model compatibility:** CLN-0 and looped model forward paths accept the new feature size; retain finite-difference gradient tests and the small overfit test.

Do not weaken existing assertions to get a pass. Keep tests deterministic.

## 5. Validation

Run the narrow K2 suite first:

```bash
cargo test --release --test k2 --test k2_model -- --nocapture
```

Then run the full suite:

```bash
cargo test --release -- --nocapture
```

Report exact commands and complete relevant output. If GPU-dependent tests skip because the CUDA driver is unavailable, report the skips explicitly. Do not describe skipped GPU coverage as tested.

The user will run the same commands on their machine and return the raw output. Sarvam must provide the exact commit SHA and the commands to run.

## 6. Acceptance criteria

This cycle is complete only when:

- The implementation and tests use the 67-feature contract.
- Active nodes can be mapped to arbitrary slots across all 32 slots.
- Every adjacency row/column and source/target marker uses the same mapping.
- The regression tests above pass.
- K2 model input dimensions are updated consistently.
- `k2/README.md` no longer describes a 35-feature token.
- No unrelated project area is modified.
- Sarvam reports what was actually executed and what remains untested.

## 7. Required Sarvam report

Return:

1. Summary.
2. Exact files changed.
3. Mapping/encoding API and feature layout.
4. Tests run, exact commands, and actual results.
5. Tests not run and why.
6. Risks or unresolved questions.
7. Commit SHA and branch.
8. Exact commands for the user to run and paste back.

## 8. Stop conditions

Stop and report before proceeding if the implementation reveals that the 67-feature contract conflicts with a necessary existing model invariant, or if a safe mapping cannot be added without changing the dataset semantics. Do not silently choose a different representation.

**Next cycle is gated on the user's test output.** Do not start the next architecture milestone in this cycle.
