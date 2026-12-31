# Cycle 008 — finalize cost semantics and reproducible matching search

**Target:** `alphamax7/ffhq-diffusion-rs` `main`  
**Parent implementation:** Cycle 007 commit `271ec02e0b7946e7bdc0f820cee8149ece693181`  
**Research status:** Cycle 007 tests pass, but cost acceptance is conditional. See updated proof status.

## Objective

Resolve remaining accounting semantics and search reproducibility gaps before selecting final matched-compute configurations. Sarvam may edit the entire FFHQ repository where justified. Keep all three model forwards and K2 data generation unchanged unless a demonstrated bug requires a separately explained fix.

## 1. Distinguish dense-equivalent and executed encoder work

Source inspection shows that enc_forward only accumulates neighbours when adj[i*L+j] != 0, and the flags projection only multiplies rows for nonzero flag values. The current primary formula charges L²d for aggregation and 3Ld for flags; these are dense upper bounds, not exact executed work.

Implement and report two clearly named measures:
1. **Dense-equivalent upper-bound MACs:** retain the existing convention and formulas, but label them as a dense-equivalent estimate, not actual executed MACs.
2. **Graph-dependent encoder work:** derive from the actual loops, using active/nonzero flag count and actual edge count. Since adjacency aggregation is a conditional sum, explicitly define whether each accumulation is reported as one MAC-equivalent operation or as an addition; do not silently call it a hardware MAC. Prefer separate multiply-add and addition counts if clearer.

For the rest of the model, inspect the actual forward implementation and ensure analytical matrix-product counts include each executed projection exactly once. Keep non-MAC operations separately listed as excluded. If practical, add a total arithmetic-operation estimate including encoder additions, but do not mix it into the MAC total.

The API/CLI must expose assumptions: slots, active nodes, directed edge count, nonzero flag count, and counting mode. A fixed dense upper-bound comparison may remain available. Do not claim an exact graph-independent total when actual encoder work depends on the graph.

## 2. Fix and test search bounds

The documented grid says Deep layers are at most 16, but the current search loops cycles to 32 and assigns deep.layers = cycles. Fix enumeration so:
- CLN-0 cycles range 1–32.
- Looped cycles range 1–32.
- Deep layers range 1–16.
- Any constraint tying Looped cycles to Deep layers is explicit and justified, not accidental.
- Candidate configs are valid (heads divide d; dimensions and other model constraints hold).

Add tests asserting no candidate exceeds declared bounds and the selected triple is valid.

## 3. Make candidate search reproducible

Current k2 match prints one selected triple, but does not emit the claimed feasible-candidate count or full candidate domain.

Add deterministic machine-readable output (CSV or JSON) or a documented report mode recording:
- exact grid and bounds;
- candidate configs considered for each family;
- feasible triple count under the matching rule;
- all feasible triples, or a deterministic complete candidate-results file;
- selected triple and tie-breaking rule;
- cost mode and encoder assumptions.

Do not claim a count such as 1,526 unless produced by the implementation and reproducible from the output. Avoid enormous terminal dumps by supporting a file output option. Candidate enumeration must depend only on configuration and cost, never labels, training data, validation metrics or test data.

## 4. Matched-compute comparison

Retain the existing exact 755,216 dense-equivalent MAC candidate as a regression reference if it remains valid under corrected bounds. Also report whether a match exists under graph-dependent encoder accounting. Because all three models share the same encoder configuration, explain which terms are common and which determine architecture-specific differences.

Do not select final experiment configurations based on model performance in this cycle. Do not launch training, pilot, OOD or test-set evaluation.

## 5. Tests and regression requirements

Add tests for dense-equivalent and graph-dependent encoder terms on hand-computable graphs; zero-edge and full-edge boundary cases; sparse flags / active-node count accounting; complete cost decomposition and no double-counted projections; consistent model counting conventions; search bounds and deterministic candidate output; reported feasible count matching enumerated rows; and selected triple satisfying tolerance under its explicitly named cost mode.

Keep existing K2 data/model/cost tests passing. Do not weaken assertions. Keep the known BPE 272-versus-300 failure out of scope.

## Acceptance

Cycle 008 is accepted only when dense-equivalent and graph-dependent estimates are clearly distinguished; actual encoder loops are represented faithfully; all model projection/attention/MLP costs are traced to forward code; search bounds are correct and tested; candidate counts and complete search results are reproducible; matching claims name the exact cost mode; and existing K2 tests remain green.

## Commands

Provide exact commands for:

```bash
cargo test --release --test k2 --test k2_model --test k2_cost -- --nocapture
cargo test --release -- --nocapture
cargo run --release --bin k2 -- match --tol 0.02
```

Include the new report/export command.

## Sarvam report

Provide commit and parent; files changed; exact formulas and operation semantics; example dense and graph-dependent costs; search bounds and candidate counts; complete result file location; selected triples under each mode; raw test output; and remaining limitations.

**Do not begin the pilot until Cycle 008 is reviewed and accepted.**