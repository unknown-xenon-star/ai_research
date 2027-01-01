# R2-00 Results Review — Supplied Run

**Review date:** 2027-01-01  
**Evidence source:** user-uploaded `r2_00_results(1).json`  
**Scope:** Review of the JSON's recorded R2-00 benchmark results. This is a research-side record of supplied evidence, not an independent rerun or source-code audit.

## 1. Run configuration and manifest

- Generator version: 1
- Seed: 90375510306865
- Math action budget: 24
- Proof action budget: 8
- Manifest: 300 math/train; 100 each math/structural_holdout, math/compositional_holdout, math/depth_holdout and math/adversarial; 300 entail/train; 100 each entail/val, entail/structural_holdout, entail/depth_holdout and entail/adversarial; 100 proof/train.
- Total recorded tasks: 1,500 (700 math, 700 entailment, 100 proof).

## 2. Dataset and leakage audit

The JSON reports zero for all six leakage counters:

| Check | Count |
|---|---:|
| Duplicate IDs | 0 |
| Semantic cross-split overlap | 0 |
| Semantic duplicates | 0 |
| Structural-holdout overlap | 0 |
| Visible-root leaks | 0 |
| Visible-trace leaks | 0 |

Entailment labels are exactly balanced in every split: train 150/150; validation 50/50; structural holdout 50/50; depth holdout 50/50; adversarial 50/50.

These are the generator's reported audit results. They do not independently establish that the audit implementation is complete or that all possible leakage channels are covered.

## 3. Mathematical task results

| Split | Reference | Rule-based | Random legal | Learned linear |
|---|---:|---:|---:|---:|
| Train (300) | 300/300 | 300/300 | 81/300 (27%) | 300/300 |
| Structural holdout (100) | 100/100 | 100/100 | 53/100 (53%) | 100/100 |
| Compositional holdout (100) | 100/100 | 100/100 | 25/100 (25%) | 100/100 |
| Depth holdout (100) | 100/100 | 100/100 | 3/100 (3%) | 100/100 |
| Adversarial (100) | 100/100 | 100/100 | 20/100 (20%) | 100/100 |

All reported math baselines have zero invalid actions. Random legal reaches the action budget on many tasks (219 train, 47 structural, 75 compositional, 97 depth and 80 adversarial). The learned policy reports zero budget exhaustion on all five splits.

The learned baseline is explicitly identified as `linear_softmax_over_candidates`: 22 features, 22 parameters, 176 model bytes, 30 epochs, learning rate 0.05, 300 training examples, 2,316 training states and 11,510 candidate evaluations. Loss decreases from 1.5466 to 0.1226. Recorded training and evaluation times are 0.372 s and 0.026 s.

The learned policy's reported 100% completion on 700 bounded benchmark equations is a promising result for this environment. It is not evidence of general mathematical reasoning. The model is a tiny linear scorer over candidate features, not a general neural reasoner. The benchmark results alone do not establish generalization beyond the generated task distribution.

## 4. Entailment results

The truth-table baseline scores 100% on train (300/300), validation (100/100), structural holdout (100/100), depth holdout (100/100) and adversarial (100/100).

The random baseline scores 51.67%, 50%, 48%, 54% and 50%, respectively. The majority-class baseline is 50% on every split.

This JSON reports no learned entailment policy. The truth-table result demonstrates the bounded semantic baseline, not learned logical reasoning.

## 5. Proof results

| Baseline | Proved | Invalid actions | Budget exhausted |
|---|---:|---:|---:|
| Reference | 100/100 (100%) | 0 | 0 |
| Rule-based | 100/100 (100%) | 0 | 0 |
| Random legal | 0/100 (0%) | 0 | 100 |

This JSON reports no learned proof policy. The results show the bounded reference and rule-based proof procedures solve the supplied proof tasks, while random legal action selection does not.

## 6. Interpretation and research decision

**Assessment:** R2-00's supplied benchmark results are internally encouraging: balanced entailment splits, zero reported leakage counters, perfect learned math completion on the five listed splits, and perfect reference/rule-based results for the bounded entailment and proof tasks.

**What is supported:**
- The uploaded JSON records the manifest, split balance, leakage counters and baseline metrics above.
- The learned 22-parameter math candidate scorer completes all 700 listed math tasks within the recorded action budget.
- Random legal selection is substantially weaker, especially on the depth holdout.
- The deterministic truth-table and proof baselines solve their listed bounded tasks.

**What is not established:**
- General mathematical or logical reasoning.
- Learned entailment or learned proof capability.
- Generalization to task families, operators, depths or distributions not represented by these splits.
- Independent correctness of the generator, evaluator, checker or leakage audit from this JSON alone.
- Reproducibility across multiple seeds or independent environments.

The previously supplied host test output separately reported 16/16 tests passing. That test count is not contained in this JSON and is recorded here only as separate user-supplied conversation evidence; it has not been independently rerun as part of this review.

## 7. Required next step

Retain this review as the research record of the supplied JSON. R2-00 implementation closeout still requires reconciling the implementation repository's report, captured test output and machine-readable results with the current source and run provenance. R2-01 Phase 0 remains responsible for that implementation-side evidence closeout before its new expression-tree work proceeds.

---
*Provenance note: all numerical results in this document are transcribed from the user-uploaded `r2_00_results(1).json`. No missing measurements have been inferred or filled in.*
