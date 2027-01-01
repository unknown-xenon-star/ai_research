# R2-01C — Experiment Record

**Date:** 2027-01-01  
**Implementation repository:** [alphamax7/ffhq-diffusion-rs](https://github.com/alphamax7/ffhq-diffusion-rs)  
**Branch:** `r2-01c`  
**Reported implementation commit:** `4096105` (parent `1cef9fe`, R2-01B)

## Objective

Test learned action selection in a bounded expression-reduction environment where action costs depend on the current expression size and a finite budget makes action choice consequential.

## Environment

A reduction costs `op_cost(kind) × (1 + operators in tree)`, with operator base costs Neg=1, Add=2, Sub=3, Mul=5, Div=7. Swap costs 1 and Stop costs 0. Actions are legal only when affordable; the budget is set relative to optimal cost, with a zero-slack budget holdout.

## Reported results

Sarvam's implementation summary reported:

- Anti-shortcut gate passed: reference policy 100%; greedy 92.5–99%; first-legal 11.5–43.8%; constant reduce preference 32.2–79.2%; random legal 15–59.8%; bias-only 32.2–79.2%.
- Learned encoder: validation 100%; structural holdout 98.8–99.2%; compositional holdout 100%; depth holdout 96.2–97.8%; budget holdout 99.0–99.5%; adversarial holdout 99.2–99.8%.
- Bias-only baseline: validation 79.2%; structural 37.2%; compositional 40.2%; depth 55.2%; budget 68.2%; adversarial 32.2%.
- Reported model size: 3,110 parameters (24,880 bytes); three training seeds.
- Reported focused test results: R2-01C 6 passed; R2-00 16 passed; R2-01 15 passed.

These figures are transcribed from the implementation summary supplied for review; they were not independently rerun in this research record.

## Interpretation and limitation

R2-01C is a meaningful bounded result: under its reported evaluation, the tree encoder substantially outperformed a bias-only policy across the listed held-out splits. The task still represents a narrow operator-scheduling problem, and the greedy heuristic was already strong (92.5–99%). The result does not establish broad mathematical reasoning, general planning, or general intelligence. The model's input does not directly include price; its learned representation must infer useful action ranking from the expression structure.

## Status

**R2-01C is recorded as a completed bounded experiment.** Do not reopen it for another round of audits or extensions absent a concrete correctness issue.

The next authorized experiment is [R2-02 — Multi-Step Goal-Directed Planning](R2_02_TASK.md), which moves from selecting an action under a budget to completing dependent multi-step plans toward explicit goals.
