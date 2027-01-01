# I3 — Research Programme: Continuously Expandable Neural Networks

**Status:** Research proposal; no implementation or empirical result is claimed.  
**Created:** 2027-01-01  
**Project name:** I3  
**Primary objective:** Investigate neural networks that can expand their trainable parameter count during learning while retaining and improving previously acquired capabilities.

## 1. Executive definition

I3 is a research programme for a neural architecture whose capacity is not fixed once at initialization. It begins with a relatively small model and can undergo repeated, evidence-triggered expansion events: adding units, layers, connections, or reusable modules. New capacity must be integrated into the existing model, trained, evaluated, and retained only when it provides measurable benefit.

The intended long-term application is mathematical and logical reasoning. I3 is not defined as a larger language model, a particular transformer variant, or merely a continual-learning system. Its defining research question is:

> Can a model learn when its current computational capacity is insufficient, expand the relevant part of its architecture, preserve useful prior behaviour, and gain robust new capabilities at a better resource/performance trade-off than fixed-capacity alternatives?

“Continuously increasing” means repeated growth opportunities throughout training or deployment, not a mathematically continuous parameter count. Neural units, layers, edges, and modules are discrete objects; parameter count changes at discrete expansion events.

## 2. Scope and non-goals

### In scope
- Growth of trainable parameters during a model's lifetime.
- Growth triggers based on measured learning limitations, not arbitrary schedules alone.
- Function-preserving or low-disruption expansion.
- Knowledge transfer between old and new components.
- Continual learning, retention, consolidation, and optional pruning.
- Mathematical and logical reasoning as demanding evaluation domains.
- Compute-, memory-, and parameter-matched comparisons against fixed-size models.

### Not assumed
- That more parameters necessarily mean more intelligence.
- That a single universal growth trigger exists.
- That growth must always add depth.
- That the final architecture must be a transformer.
- That I3 should replace or be merged with the separate R2 reasoning programme before evidence exists.

### Non-goals for the first research phase
- Building a production-scale general-purpose LLM.
- Unbounded growth without memory/compute limits.
- Adding modules for every individual task.
- Claiming continual learning merely because the model has more parameters over time.

## 3. Research foundations

I3 should build on, but not simply reproduce, established lines of work.

### 3.1 Constructive neural networks

Constructive methods address the problem that the required network size is not always known in advance. They add units or connections as learning proceeds. Cascade-style architectures are important historical foundations. Research also documents limitations of particular constructive topologies, so I3 must compare growth operators rather than assume that adding units to one topology is universally sufficient.

Representative sources:
- Giles et al. (1995), *Constructive Learning of Recurrent Neural Networks: Limitations of Recurrent Cascade Correlation and a Simple Solution*, IEEE Transactions on Neural Networks. DOI: https://doi.org/10.1109/72.392247
- Lahnajärvi et al. (2002), *Evaluation of constructive neural networks with cascaded architectures*, Neurocomputing. DOI: https://doi.org/10.1016/S0925-2312(01)00630-0
- Mohamed et al. (2021), *A New Cascade-Correlation Growing Deep Learning Neural Network Algorithm*. https://doi.org/10.3390/algorithms14050158

### 3.2 Function-preserving network expansion

Net2Net studies transformations that transfer a smaller network into a wider or deeper network while preserving its represented function under specified conditions. This is highly relevant to I3: expansion should not randomly destroy the behaviour of the pre-expansion model.

Representative source:
- Chen, Goodfellow & Shlens (2016), *Net2Net: Accelerating Learning via Knowledge Transfer*, ICLR. https://arxiv.org/abs/1511.05641

Important limitation: function preservation at the instant of expansion does not guarantee stable optimization afterwards, retention under continued training, or improved reasoning. These must be measured separately.

### 3.3 Continual and progressive learning

Progressive learning and adaptive progressive continual learning investigate capacity expansion as new tasks arrive, often to reduce catastrophic forgetting. I3's ambition is broader: growth may be triggered by limitations within a task or by new compositional capabilities, not only by a task boundary.

Representative sources:
- Fayek, Cavedon & Wu (2020), *Progressive learning: A deep learning framework for continual learning*, Neural Networks. DOI: https://doi.org/10.1016/j.neunet.2020.05.011
- Xu et al. (2022), *Adaptive Progressive Continual Learning*, IEEE TPAMI. DOI: https://doi.org/10.1109/TPAMI.2021.3095064

### 3.4 Dynamic sparse training

Dynamic sparse training changes active connectivity during optimization, rather than necessarily increasing total allocated parameter tensors. It provides useful mechanisms for reallocating connectivity and studying capacity efficiency. It is related to I3, but changing a mask over a fixed parameter budget is not the same as increasing the model's total parameter count.

Representative source:
- Liu et al. (2020), *Dynamic Sparse Training: Find Efficient Sparse Network From Scratch With Trainable Masked Layers*. https://arxiv.org/abs/2005.06870
- Lasby et al. (ICLR 2024), *Dynamic Sparse Training with Structured Sparsity*. https://proceedings.iclr.cc/paper_files/paper/2024/hash/8c5f30296296d2ae402ebbd09aaa9c12-Abstract-Conference.html

## 4. Core research hypotheses

**H1 — Adaptive capacity:** An evidence-triggered growth policy can achieve a better capability/resource trade-off than a fixed architecture selected before training.

**H2 — Safe expansion:** Function-preserving or low-disruption initialization can substantially reduce immediate loss of existing behaviour during growth.

**H3 — Selective specialization:** Adding modules with controlled access to shared representations can improve compositional mathematical and logical reasoning without requiring every new capability to modify the entire network.

**H4 — Retention:** A combination of replay, regularization, routing constraints, and consolidation can limit catastrophic forgetting as the architecture changes.

**H5 — Growth efficiency:** A growth controller can avoid unnecessary expansion and produce better results than fixed-interval growth at comparable compute.

Each hypothesis is falsifiable. Failure to beat fixed-capacity baselines is a valid result and must not be hidden by reporting parameter growth alone.

## 5. Candidate architecture families

Do not select a winner before controlled experiments. Compare at least these families.

| Family | Expansion operation | Strength | Main risk |
|---|---|---|---|
| Unit-growing | Add neurons/channels to existing layers | Fine-grained capacity changes | Limited ability to add depth or new computation paths |
| Layer-growing | Insert or append layers | Adds depth and transformations | Optimization disruption and latency |
| Module-growing | Add reusable blocks/subnetworks | Natural specialization and routing | Routing complexity and inactive modules |
| Connection-growing | Add edges to a sparse/dynamic graph | Fine-grained connectivity | May not provide efficient hardware execution |
| Hybrid | Combine module growth with internal width/depth changes | Flexible allocation | More difficult to attribute benefits |

Initial preferred candidate for investigation: **module-growing with a stable shared core**, while retaining unit-growing and layer-growing baselines. This is a research preference, not an established result.

## 6. Proposed reference architecture

The initial conceptual system contains five subsystems:

1. **Stable core:** shared representations and computations used by existing capabilities.
2. **Growth monitor:** tracks validation behaviour, learning progress, gradient/activation diagnostics, and resource use.
3. **Expansion operator:** creates units, layers, or modules and initializes their parameters.
4. **Integration and routing:** determines how new components receive information and contribute to outputs.
5. **Retention and consolidation:** protects useful prior behaviour, detects redundancy, and optionally merges, freezes, or removes components.

A separate verifier should evaluate reasoning outputs. The verifier must not leak answer labels or future solution information into the model's input or growth controller.

### 6.1 Growth lifecycle

1. Train the current architecture.
2. Evaluate on held-out and compositional validation tasks.
3. Determine whether poor performance is persistent and attributable to capacity rather than data, optimization, or implementation defects.
4. Select a growth operation and target location.
5. Initialize new parameters, preferably preserving the old model's function at the expansion boundary.
6. Train the expanded model.
7. Evaluate capability gain, retention, compute, memory, and latency.
8. Keep the expansion only if pre-registered acceptance criteria are met; otherwise revert or revise it.
9. Repeat subject to explicit resource ceilings.

## 7. Growth controller: candidate signals

No single signal should trigger growth in the first version. Candidate signals to test:

- **Validation plateau:** held-out performance stops improving despite adequate optimization.
- **Compositional generalization gap:** training performance is strong but new combinations of known concepts fail.
- **Persistent error clusters:** repeated failures concentrate in a capability or representation family.
- **Gradient/activation evidence:** signs of representational bottlenecks or persistently underfit subspaces.
- **Learning progress:** the rate of improvement from additional training is low relative to the expected gain from expansion.
- **Resource efficiency:** expected benefit per added parameter, FLOP, memory unit, and inference latency.

A growth event must not be triggered solely by one noisy minibatch, one high loss, or a fixed step count. Require persistence across evaluation windows and compare against the baseline of simply training the existing model longer.

The controller itself can be:
- Rule-based initially, to keep the first experiments interpretable.
- Learned only after a reliable dataset of growth decisions and outcomes exists.
- Evaluated against random, periodic, plateau-only, and oracle-upper-bound policies. The oracle is diagnostic only and cannot be used as a deployable controller.

## 8. Expansion and initialization methods

Evaluate separate operators:

- **Width expansion:** add channels/neurons and map old weights into the widened layer.
- **Depth expansion:** insert a near-identity or otherwise function-preserving block where mathematically appropriate.
- **Module expansion:** add a module initialized to have zero or controlled initial contribution, then learn its routing and parameters.
- **Sparse connectivity expansion:** add edges according to gradients or other signals, distinguishing active connections from allocated parameter count.

For every operator, record:
- Parameter count before and after.
- Output discrepancy immediately before and after expansion on a fixed probe set.
- Training loss discontinuity.
- Optimizer-state initialization/migration policy.
- Gradient flow into new and old parameters.
- Memory, FLOPs, throughput, and inference latency.

Do not claim function preservation without measuring the output discrepancy and specifying the conditions under which the transformation is expected to preserve the function.

## 9. Knowledge retention and consolidation

Expansion can cause catastrophic forgetting even if the new model initially reproduces the old function. Investigate:

- Replay of representative earlier examples.
- Distillation from pre-expansion checkpoints.
- Parameter regularization for important old weights.
- Stable routing or protected modules for mature capabilities.
- Selective freezing, with controlled unfreezing experiments.
- Module merging, pruning, or deactivation when components are redundant.
- Periodic regression suites covering old tasks.

Measure both backward transfer and forward transfer. A system that never forgets only because it freezes almost everything may also fail to learn; retention and plasticity must be measured together.

## 10. Reasoning domain and curriculum

I3's long-term target is strong mathematical and logical reasoning. Start with controlled synthetic domains where ground truth and independent verification are possible.

### Phase A — Basic operations
- Integer arithmetic and algebraic transformations.
- Propositional logic and truth-functional equivalences.
- Short proof/action sequences with explicit legal-action validators.

### Phase B — Compositional reasoning
- Equations with more terms and reordered representations.
- Multi-step algebra and mixed operation sequences.
- Nested logical formulae and proof composition.
- Structural splits that hold out combinations, not merely random examples.

### Phase C — Long-horizon reasoning
- Longer derivations.
- Multiple interacting constraints.
- Planning with intermediate state.
- Recovery from invalid intermediate proposals.

### Phase D — Transfer
- New symbols and opaque identifiers.
- New term orderings and syntax variants.
- New compositions of known operators.
- Cross-task transfer between mathematical and logical structures.

Every task must have a deterministic reference solver or independent checker where possible. Report final-answer correctness separately from intermediate trace validity.

## 11. Experimental programme

### I3-00 — Literature and design freeze
Deliver a bibliography, taxonomy of growth operations, explicit definitions of parameter count and compute, and a short list of candidate baselines. No implementation claims.

### I3-01 — Minimal growth sandbox
Use a small controlled task and a simple neural network. Implement fixed-size, unit-growing, layer-growing, and module-growing variants. Validate that growth actually changes the architecture and parameter count as reported.

### I3-02 — Expansion preservation
Measure pre/post expansion output discrepancy, loss discontinuity, gradient flow, and optimizer-state behaviour. Compare random initialization against function-preserving or zero-contribution initialization.

### I3-03 — Growth-trigger experiment
Compare fixed-interval, plateau-based, persistent-error, gradient-informed, and random growth policies. Include a “train longer without growing” control.

### I3-04 — Retention and consolidation
Introduce sequential task distributions. Measure old-task retention, new-task learning, transfer, growth, and pruning/merging effects.

### I3-05 — Mathematical reasoning
Test arithmetic and algebraic transformation tasks with structural and compositional holdouts.

### I3-06 — Logical reasoning
Test propositional inference and proof construction with independent validators.

### I3-07 — Joint reasoning and scaling
Test whether a shared core plus specialized modules transfers across mathematical and logical domains. Conduct controlled scaling experiments.

### I3-08 — Long-running growth
Evaluate repeated growth cycles, resource ceilings, stability, checkpoint compatibility, and whether growth saturates or continues productively.

## 12. Required baselines and ablations

At minimum compare:
1. Fixed-small model.
2. Fixed model matching I3's final parameter count.
3. Fixed model matching I3's total training compute.
4. Fixed model matching I3's inference compute/latency where feasible.
5. Same architecture with random growth.
6. Same architecture with periodic growth.
7. Same architecture with no retention mechanism.
8. Same architecture without function-preserving initialization.
9. Each growth family independently.
10. A simple symbolic/reference solver as a task ceiling, not a neural baseline.

The final-size fixed model is essential: otherwise I3 may appear better merely because it ends larger. The equal-compute baseline is also essential: growth operations have overhead.

## 13. Metrics and reporting requirements

### Capability
- Exact answer accuracy.
- Valid derivation/proof rate.
- First invalid step and error category.
- Generalization to held-out compositions.
- Robustness to permutation, renaming, and irrelevant distractors.
- Calibration and abstention quality.

### Growth
- Total and trainable parameter count at every checkpoint.
- Number, type, and location of growth events.
- Added and removed parameters.
- Module utilization and routing entropy.
- Growth trigger precision/recall against post-hoc capacity diagnostics.

### Retention
- Old-task performance before and after every growth event.
- Forgetting measure and backward/forward transfer.
- Replay and consolidation overhead.

### Resources
- Training FLOPs or a clearly stated proxy.
- Peak and steady-state memory.
- Tokens/examples per second.
- Inference latency and throughput.
- Checkpoint size and expansion overhead.

Every result must include seeds, dataset-generation details, splits, code revision, hardware, optimizer settings, and denominators. Report mean and variability across multiple seeds. Publish failed growth events and negative results.

## 14. Key risks and falsification conditions

| Risk | Required response |
|---|---|
| Growth is triggered by noisy validation metrics | Persistence windows, confidence intervals, and no-growth controls |
| More parameters do not improve capability | Reject the growth operation or controller |
| New modules remain unused | Measure utilization; test routing and initialization |
| Existing skills degrade | Retention tests, replay/distillation, rollback |
| Parameter count grows without bound | Hard parameter, memory, and latency budgets |
| Growth overhead outweighs benefits | Compare total compute and wall-clock time |
| Architecture becomes difficult to train | Simplify growth operators and isolate causes |
| Results depend on one benchmark | Multiple task families and compositional splits |
| Dynamic topology is inefficient on hardware | Measure actual throughput, not theoretical sparsity alone |

I3's central hypothesis is weakened or falsified if, under fair controls, adaptive growth does not improve capability/resource trade-offs, or if gains disappear when compared with fixed-size models trained at matched compute and final size.

## 15. Initial implementation recommendation

Do not begin with a large transformer or a complex learned growth controller.

The first useful prototype should be deliberately small:
- A simple shared neural core.
- One explicit module-addition operation.
- A deterministic, rule-based growth trigger.
- Function-preserving/zero-contribution initialization.
- A fixed synthetic reasoning task.
- A pre-expansion regression set.
- A fixed-size model trained longer as a control.
- Full parameter, compute, and retention measurements.

This prototype tests the fundamental lifecycle before adding architectural complexity. If module growth cannot be shown to work in a small controlled setting, scaling it up would make failures harder to diagnose.

## 16. Relationship to R2

I3 and R2 are separate programmes with different primary questions:

- **R2:** How should a model represent and perform mathematical and logical reasoning?
- **I3:** How should a model adapt its own capacity over time while retaining and improving learned capabilities?

They may eventually be combined, with I3 providing adaptive capacity to an R2-style reasoning system. This integration is conditional on I3 demonstrating reliable growth and retention. R2 must not be treated as evidence that I3 works, and I3 must not inherit R2's implementation assumptions without testing.

## 17. Current status and open questions

**Established from literature:** constructive networks, progressive/continual expansion, function-preserving transformations, and dynamic sparse connectivity are real research directions.

**Not established:** that an architecture combining these ideas will produce better general mathematical/logical reasoning, that a learned growth controller will outperform simple policies, or that indefinite growth is stable or economical.

**No I3 model has been implemented or trained in this programme. No parameter count, benchmark score, or performance improvement is claimed.**

Open decisions for I3-00:
1. Should the first prototype use a multilayer perceptron, a small transformer, or a simple recurrent model?
2. Which expansion family should be the primary candidate after the initial comparison?
3. What hardware and memory ceiling should constrain the first prototype?
4. Which minimal arithmetic/algebra and propositional-logic tasks should form the first benchmark?
5. Should growth be allowed during a task, between tasks, or both?

These decisions should be resolved by literature review and a small design comparison, not guessed from the desired final scale.

## 18. References

1. Giles, C. L. et al. (1995). *Constructive Learning of Recurrent Neural Networks: Limitations of Recurrent Cascade Correlation and a Simple Solution*. IEEE Transactions on Neural Networks, 6(4), 829–836. https://doi.org/10.1109/72.392247
2. Lahnajärvi, J. J. T., Lehtokangas, M. I., & Saarinen, J. P. P. (2002). *Evaluation of constructive neural networks with cascaded architectures*. Neurocomputing, 48, 573–607. https://doi.org/10.1016/S0925-2312(01)00630-0
3. Chen, T., Goodfellow, I., & Shlens, J. (2016). *Net2Net: Accelerating Learning via Knowledge Transfer*. ICLR. https://arxiv.org/abs/1511.05641
4. Fayek, H. M., Cavedon, L., & Wu, H. R. (2020). *Progressive learning: A deep learning framework for continual learning*. Neural Networks, 128, 345–357. https://doi.org/10.1016/j.neunet.2020.05.011
5. Xu, J. et al. (2022). *Adaptive Progressive Continual Learning*. IEEE TPAMI. https://doi.org/10.1109/TPAMI.2021.3095064
6. Liu, J. et al. (2020). *Dynamic Sparse Training: Find Efficient Sparse Network From Scratch With Trainable Masked Layers*. https://arxiv.org/abs/2005.06870
7. Lasby, M. et al. (2024). *Dynamic Sparse Training with Structured Sparsity*. ICLR 2024. https://proceedings.iclr.cc/paper_files/paper/2024/hash/8c5f30296296d2ae402ebbd09aaa9c12-Abstract-Conference.html
8. Mohamed, S. A. E.-M. et al. (2021). *A New Cascade-Correlation Growing Deep Learning Neural Network Algorithm*. Algorithms, 14(5), 158. https://doi.org/10.3390/algorithms14050158
