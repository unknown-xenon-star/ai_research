# R2-06 — Error Detection, Diagnosis and Repair

**Status:** Pre-authorized batch task; execute after R2-05  
**Implementation repository:** `alphamax7/ffhq-diffusion-rs`  
**Required branch:** `r2-06`, based on the completed `r2-05` branch

## Objective
Test whether the model can detect an invalid intermediate step, identify the source of the error and repair a reasoning trace while preserving already-valid work.

## Environment
Use bounded mathematical derivations and/or proof traces from earlier R2 task formats. Generate correct traces, then inject controlled single and multiple faults: invalid operation, sign/arithmetic error, illegal inference, dropped premise, incorrect variable substitution or invalid assumption discharge. Mark fault location only for supervised training; do not expose it at inference. Include plausible but valid alternative steps as hard negatives.

## Independent checker and repair oracle
A deterministic checker must identify the earliest invalid step and explain the violated rule in structured form. A repair reference may search for valid continuations, but checker and repair oracle must remain independent of the learned model. Do not treat a checker message as an answer unless the task explicitly tests checker-guided repair.

## Learned system
Input the original problem and a possibly corrupted trace. Output validity status, suspected error location/category, and a repaired valid continuation or a justified inability to repair. Separate detection, localization and repair metrics. Prevent access to injected-fault metadata.

## Evaluation
Hold out fault combinations, trace lengths, expression/proof structures and fault positions. Include clean traces, multiple faults, ambiguous-but-valid traces and unrecoverable cases. Compare random localization, syntax/rule-only checks, the exact checker, and learned detection/repair. Evaluate without oracle rescue.

Report detection precision/recall, localization accuracy, repaired-trace checker acceptance, full repair success, false alarms on clean traces and per-split counts across three seeds.

## Required evidence
Deliver fault generator, independent checker, repair reference, model, tests, reproducible command, report, JSON, test output and commit hash on branch `r2-06`. Test each fault class, clean-trace handling, repair replay, no hidden labels and split separation. Run focused and R2 regression tests.

## Completion and scope
A repair counts only if the independent checker accepts the complete result. Report failures honestly. Do not begin R2-07 inside this task. Finish once and stop.
