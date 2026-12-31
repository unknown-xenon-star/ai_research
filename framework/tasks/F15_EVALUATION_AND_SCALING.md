# F15 — Evaluation and Scaling

## Objective
Increase dataset and model scale based on measured learning curves and hardware constraints.

## Dataset scaling
Use staged volumes and track unique canonical problems, template families, domain balance, difficulty distribution, generator rejection rates and contamination. Split by template/family where applicable, not only random rows. Keep a frozen benchmark suite.

## Model scaling
Sweep width, depth, latent iterations, context length and parameter count independently where possible. Include a small baseline and matched-compute comparisons. Record parameter count, activation memory, optimizer memory, peak GPU memory, tokens/examples per second, step time and inference latency.

## Reasoning metrics
Report exact answer accuracy, partial/step accuracy only when a valid rubric exists, calibration, consistency under paraphrase/permutation, compositional OOD, difficulty extrapolation and per-domain performance. For generated tasks compare against exact oracle. Include error taxonomy.

## Statistical discipline
Use multiple seeds; paired examples; confidence intervals; no test-driven tuning. Keep exploratory runs clearly labelled. Report all failures and resource limits.

## Hardware
Detect capabilities at runtime. Avoid hardcoding assumptions about GPU VRAM. Provide safe batch/sequence defaults and gradient accumulation or checkpointing only when correctly implemented.

## Acceptance
Produce scaling curves and a resource report; justify next scale step from evidence. Do not claim improvement unless uncertainty and matched compute support it. Commit.
