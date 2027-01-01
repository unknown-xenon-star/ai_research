# R2-12 — Uncertainty, Calibration and Selective Reasoning

**Status:** Pre-authorized sequential task; execute after R2-11  
**Implementation repository:** `alphamax7/ffhq-diffusion-rs`  
**Required branch:** `r2-12`, based on the completed `r2-11` branch

## Objective
Test whether the compact R2 system can recognize when it is likely to be wrong, distinguish solvable from unsupported or ambiguous cases, and abstain rather than produce unjustified answers.

## Benchmark
Use bounded tasks from the established R2 domains. Include:
- ordinary in-distribution solvable instances;
- longer or larger instances beyond demonstrated capability;
- malformed or semantically inconsistent inputs;
- genuinely ambiguous cases with multiple valid outputs;
- unsolvable or no-solution cases where the formal semantics establish that status;
- distribution-shifted but still solvable instances.

Specify the correct status labels precisely: solved, multiple-valid-solutions, unsolvable, malformed, or outside supported bound. Do not conflate failure of bounded search with mathematical impossibility.

## Model and protocol
Use the strongest R2-11 model without changing its core architecture for the primary evaluation. Add a confidence/status head or calibrated wrapper as a separately reported variant. At inference, the system may answer, return a set of valid alternatives, or abstain with a structured reason. It must not access oracle outputs or test labels.

## Evaluation
Report task success conditional on answering, coverage, risk-versus-coverage curves, calibration (Brier score and expected calibration error where probabilities are meaningful), false-answer rate, correct abstention rate and status classification. Evaluate each domain and difficulty stratum separately. Compare always-answer, fixed-confidence threshold, simple heuristic confidence and learned selective prediction. Include three seeds for trained variants.

## Required evidence
Commit dataset construction, status definitions, model/wrapper, independent checkers, tests, reproducible command, report, JSON, test output and commit hash on branch `r2-12`. Tests cover ambiguous valid outputs, truly unsolvable cases, malformed inputs, confidence computation, threshold behavior and no oracle leakage. Run focused and R2 regression tests.

## Completion and scope
Do not claim calibrated real-world confidence from synthetic tasks. Report coverage and error trade-offs honestly. Do not begin R2-13 within this task. Finish once and stop.
