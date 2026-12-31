# F13 — Mathematics and Reasoning Data

## Objective
Add verified multi-domain training/evaluation data infrastructure after the framework is reusable. Do not train a large model in this task.

## Domains
Arithmetic and number sense; algebra and equation solving; sequences; elementary number theory; geometry where exact symbolic verification is possible; propositional/first-order logic fragments; constraint satisfaction; graph algorithms and reachability; compositional multi-step problems.

## Data design
Every record has stable ID, domain, skill tags, difficulty, problem representation, target, optional derivation/trace, generator/version, seed and verification status. Keep natural-language surface form separate from canonical symbolic form where possible.

## Correctness
Use exact symbolic/programmatic oracles for generated problems. Never accept model-generated answers as ground truth without independent verification. Store derivation traces as supervision only when their steps are valid and reproducible. Deduplicate by canonical form and near-duplicate template families across splits.

## Curriculum
Start from primitives, combine skills progressively, then test unseen compositions and difficulty extrapolation. Balance domains and avoid letting easy high-volume tasks dominate.

## Evaluation isolation
Maintain separate train/validation/test generators and seeds. Include held-out templates, operators, value ranges and compositions. Do not tune on test.

## Acceptance
Implement typed schemas and at least two independently verified generators plus tests. Document oracle limits and leakage checks. Commit; no large-scale training.
