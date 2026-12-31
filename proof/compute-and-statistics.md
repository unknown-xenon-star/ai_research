# Compute Accounting and Statistical Evidence

## 1. Matched inference compute

The primary comparison uses one predeclared inference-FLOP budget. Initial target: match total inference FLOPs per example within 2%; freeze the exact tolerance before final testing.

Count all executed operations:
- input encoder;
- latent initialization;
- cross-attention projections and attention products;
- self-attention projections and attention products;
- MLPs and normalization under the chosen convention;
- every recurrent update actually executed;
- decoder and output head.

State the counting convention. Recommended: 1 multiply-accumulate (MAC) = 2 FLOPs. State whether elementwise operations, softmax, normalization, activations, and masking are included or excluded. Use the same convention for all models.

For dense attention with query length Q, key/value length N, and model width d, the two attention matrix products scale approximately as 2QNd MACs per attention layer under the usual full-width projection convention, before projection and feed-forward costs. For self-attention Q=N; for latent-to-input cross-attention Q=K and N=L. Derive the exact count from implemented dimensions and heads rather than relying on this shorthand.

Do not compare only recurrent-block FLOPs. Encoder, initialization, decoder, and recurrence all count.

## 2. Report compute metrics separately

Report:
- trainable parameter count;
- training FLOPs or a transparent training-compute proxy;
- inference FLOPs per example;
- peak allocated/reserved VRAM;
- batch-1 latency and stated batch latency;
- throughput.

Equal FLOPs do not imply equal latency. GPU kernel efficiency, memory movement, launch overhead, tensor dimensions, and parallelism affect wall-clock performance.

## 3. Capacity and optimization controls

Pilot model sizes may begin around 1–5M parameters. This is an engineering starting range, not a scientific conclusion.

Before interpreting OOD failure:
- verify the model can fit the training distribution;
- plot training and validation learning curves;
- inspect training accuracy and loss;
- compare multiple seeds;
- distinguish under-capacity, optimization failure, and OOD generalization failure.

Exploratory settings:
- latent slots K ∈ {8,32,128};
- recurrence depths T ∈ {1,2,4,8,16,32,48}.

This is a search space, not a presumed optimum. Do not assume graph path length equals required neural recurrence depth. Fixed-depth and random-depth training are optional controlled ablations.

## 4. Statistical unit and uncertainty

Use at least five independent training seeds per architecture/configuration initially. Evaluate every seed on the same frozen test examples.

For example i, define paired difference Δ_i = accuracy_CLN,i − accuracy_baseline,i.

The analysis must account for:
1. variation across independently trained seeds;
2. variation across held-out graph examples.

An example-only bootstrap from one seed does not capture training-seed variability. Use a hierarchical/clustered bootstrap or mixed-effects analysis that retains seed and example structure. Specify the resampling unit and interval construction in the final report.

Report per-seed scores, aggregate means, paired differences, confidence intervals, and all test slices. Do not treat every seed-example prediction as independent.

## 5. Test discipline

- Tune only on training and validation.
- Freeze architecture, hyperparameters, FLOP budget, and decision criteria before final test evaluation.
- Do not repeatedly inspect final test to select models.
- Use identical held-out examples for paired comparisons.
- Report every predeclared slice, not only the best one.
- Keep graph-size, path-length, and combined stress tests separate.

## 6. Provisional success criterion

A result supports the primary hypothesis only if:
- CLN-0 improves mean paired accuracy by at least 5 percentage points over each neural baseline;
- each paired 95% interval is entirely above zero;
- inference FLOPs satisfy the predeclared matching tolerance;
- generator, oracle, leakage, and shortcut checks pass.

Freeze this criterion before final test access. It is not proof of broad reasoning ability.


## 7. Cycle 010 evidence status

The supplied `k2_stats.py` output lists empty seed arrays for all three model families and reports no paired seeds. It therefore computes no model accuracy or paired confidence interval and returns `NOT SUPPORTED`. This is missing experiment data, not a negative performance result. The pre-registered minimum is five seeds per architecture. Until predictions from at least five valid paired seeds are available, no statistical conclusion about CLN-0 versus either baseline is justified.
