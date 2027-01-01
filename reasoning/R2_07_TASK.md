# R2-07 — Causal and Counterfactual Reasoning

**Status:** Pre-authorized batch task; execute after R2-06  
**Implementation repository:** `alphamax7/ffhq-diffusion-rs`  
**Required branch:** `r2-07`, based on the completed `r2-06` branch

## Objective
Test whether the model can reason about interventions and counterfactual outcomes in a fully specified causal system, rather than relying on correlations or surface patterns.

## Environment
Generate small deterministic structural causal models with explicitly defined variables, directed dependencies and structural equations. Tasks ask for observational consequences, effects of interventions (do-operations), and counterfactual outcomes for a specified unit/world. Include confounding, mediated effects, irrelevant variables, interacting causes and cases where conditioning differs from intervention. Keep all equations and variable domains finite and exact.

## Reference and verification
Implement an independent evaluator by direct enumeration of the specified structural equations. Verify all generated labels by exhaustive evaluation. Distinguish observational, interventional and counterfactual query semantics explicitly.

## Learned system
Input the causal graph, structural equations and query in a bounded encoding. Predict the requested value/distribution. Do not expose precomputed answers, enumeration traces or hidden generator labels. Where useful, test both direct prediction and a sequence of explicit intermediate reasoning actions; do not require natural-language explanations.

## Splits and baselines
Hold out graph structures, equation compositions, variable counts and intervention combinations. Include matched cases where observational and interventional answers differ. Compare majority/prior, local graph heuristic, exact enumeration oracle and learned model. Randomize variable names and graph serialization order.

Report exact answer accuracy by query type, graph-depth/size strata, calibration if probabilities are emitted, and three-seed variation. Include counts and avoid averaging away the observational/interventional distinction.

## Required evidence
Commit generator, evaluator, model, tests, reproducible command, report, JSON, test output and commit hash on branch `r2-07`. Test intervention semantics, counterfactual abduction/action/prediction, graph permutation, leakage and exact enumeration. Run focused and R2 regression tests.

## Completion and scope
Claims are limited to the generated finite causal systems. Do not infer real-world causal competence. Do not begin R2-08 inside this task. Finish once and stop.
