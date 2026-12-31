# AI Editing Instructions

These instructions govern every AI-assisted code edit in this repository.

## 1. Mission

Implement the MicroMind experiment faithfully and incrementally. The current first milestone is the graph core:
- directed graph representation;
- BFS reachability/shortest-path oracle;
- positive graph generation with exact shortest-path constraints;
- degree-preserving negative rewiring, accepted only after BFS confirms unreachability;
- fixed 32-slot node-token encoding with explicit node identity.

Do not jump ahead to neural architectures until the graph core and its tests pass.\n\n### Active cycle handoff (read this every cycle)\n\nBefore each edit in `alphamax7/ffhq-diffusion-rs`, read the newest `instructions/CYCLE_*.md` file in this repository. The cycle document is the concrete task for the current handoff and takes precedence over the broad milestone ordering above where it explicitly narrows or advances the work. If multiple cycle files exist, use the highest numbered cycle unless the user or ChatGPT explicitly identifies another one. Do not assume a cycle is complete until its acceptance criteria and user-provided test feedback have been reviewed.

## 2. Source of truth and repository navigation

Before editing:
1. Read the root `README.md`.
2. Read the relevant sections of `findings.md` and `procedure.md`.
3. Read `proof/claims-and-proof-status.md`.
4. Read the target source file and its tests in full.
5. Check the current Git state and existing changes. Never overwrite user changes.

When documents conflict, prefer the latest explicit correction in `findings.md` and the proof ledger. If the conflict cannot be resolved confidently, stop and report it rather than silently choosing.

## 3. Required editing discipline

- Make the smallest change that solves the requested issue.
- Preserve public function names and signatures unless a change is necessary; explain any necessary API change.
- Do not rewrite unrelated files or reformat entire documents.
- Do not add dependencies unless necessary. Prefer the Python standard library for the graph core.
- Do not invent test results, benchmark results, citations, or proof claims.
- Never label a test as passed unless it was actually executed and its output inspected.
- Do not claim a mathematical guarantee where the implementation only performs a check or heuristic.
- Keep deterministic tests deterministic by using explicit random seeds.
- Validate inputs and fail clearly rather than silently altering requested graph size or path length.
- Keep generated data reproducible: preserve generator version/configuration and random seeds in later dataset artifacts.
- Do not tune the generator against the final test set.

## 4. Non-negotiable graph and encoding invariants

### Graph and oracle
- Graphs are directed, unweighted, simple graphs.
- Adjacency convention: `A[u][v] == 1` means edge `u -> v`.
- Reject malformed/non-square adjacency matrices, non-binary values, and self-loops unless a future protocol explicitly permits them.
- BFS returns the exact shortest directed path length, or `None` if unreachable.
- For an adjacency-matrix implementation, state the scan complexity as O(V^2). Do not incorrectly attribute the adjacency-list O(V+E) bound to matrix scanning.

### Positive generation
- A requested shortest-path length p requires at least p+1 distinct active vertices.
- Plant a simple path of p edges.
- Add distractor edges only if the final BFS distance remains exactly p.
- Reject a sample if an added edge shortens the path. Never silently change the requested bucket.
- Record or expose rejection counts when building a bulk dataset.

### Negative generation
- A directed two-edge swap must preserve every node's in-degree and out-degree.
- A valid degree-preserving swap does not automatically produce an unreachable target.
- Run BFS on every candidate and accept it as a negative only if the target is unreachable.
- Return an explicit failure/None when no negative is found within the attempt budget; do not relabel a reachable graph as negative.
- Audit whether accepted negatives have a different distribution from positives due to rejection.

### Encoding
- Maximum input is 32 slots.
- Each slot has 32 adjacency features + 32 one-hot slot-identity features + 3 flags = 67 features.
- Adjacency row and column references must use the same slot mapping.
- Active graph nodes must be assigned across all available slots, not always packed into the first n slots.
- Source and target flags must follow the same mapping.
- Padding/active masks must be explicit.
- The exact counterexample in `tests/test_graph.py` must remain distinguishable.
- Explicit identity fixes row ownership; it does not by itself prove that every neural architecture is permutation-equivariant. Test consistent relabelings separately.

## 5. Required testing after every code edit

At minimum:
1. Run the full unit-test command in `instructions/TESTING.md`.
2. Add a regression test for every bug fixed.
3. Run a small deterministic smoke test for any changed generator/encoder behavior.
4. Report exact commands and actual output, including skipped tests and warnings.
5. If a test cannot be run, state why and provide the exact command for the user to run.

Do not hide failures by weakening assertions, increasing retry limits without explanation, or converting failures into skips. A skip is acceptable only when the tested property is genuinely impossible for a documented sample/configuration; explain it.

## 6. Dataset leakage and shortcut safeguards

Before the main dataset is considered valid:
- specify density distributions explicitly;
- report generation and rejection rates by split, size, path-length bucket, density and label;
- evaluate simple degree/statistics-only classifiers;
- evaluate neighbourhood-size / one-hop / two-hop structural baselines;
- match or stratify relevant structural statistics where feasible;
- test adversarial distractor branches, cycles/SCCs and source/target degree cases;
- ensure positive/negative pairs do not cross splits;
- keep graph-instance seeds and split manifests;
- keep graph-size extrapolation separate from path-length extrapolation.

A degree-only baseline near chance is necessary but not sufficient evidence against shortcuts.

## 7. Model implementation boundary

Do not implement CLN-0, the looped Transformer or deep Transformer as part of a graph-core bug fix unless the user explicitly asks. Once the graph core is validated, implement models as separate, reviewable milestones with shared data interfaces.

The primary architecture comparison must eventually use identical graph information, labels, splits and comparable tuning budgets. Match inference FLOPs using a documented counting convention; report latency separately.

## 8. Documentation updates

Update documentation only when the implementation changes a protocol, invariant, API or status claim. Keep one authoritative description where practical and link to it elsewhere. Mark statements as:
- mathematically proved;
- implementation-tested;
- empirical hypothesis;
- empirical result.

Never upgrade a claim to PROVED merely because a unit test passes.

## 9. Required response format after an edit

Return:
1. **Summary:** what changed and why.
2. **Files changed:** exact repository paths.
3. **Key behavior:** API/invariant changes.
4. **Tests run:** exact commands and results.
5. **Not tested:** anything not executed.
6. **Risks/open questions:** only material ones.
7. **Commit:** hash and branch, if committed.

Do not say “all tests pass” unless the complete suite was run successfully.

## 10. Stop conditions

Stop and ask/report rather than guessing if:
- requirements conflict;
- a requested path length is infeasible;
- a graph label cannot be verified by the oracle;
- a change would alter the frozen experiment protocol;
- existing user changes may be overwritten;
- a test failure suggests a deeper specification ambiguity.
