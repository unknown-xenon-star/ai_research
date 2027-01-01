# Research Review: Reusable General Reasoning Systems

**Status:** G0 research deliverable — 1 January 2027  
**Scope:** Literature-grounded architecture and training review; not implementation authorization.

## Executive conclusion

The evidence supports testing a modular multi-domain reasoner, but does not establish that one neural architecture will transfer automatically across mathematics, logic, algorithms and planning. The recommended research decomposition is:

1. Domain adapters preserve each task's native semantics and representation.
2. A shared learned controller selects typed actions, subgoals, recovery decisions and halting.
3. Deterministic environments execute only the selected primitive.
4. Independent verifiers check transitions and terminal goals.
5. Frozen structural, compositional, horizon, recovery and cross-domain tests determine whether sharing helps.

Start with a small shared recurrent controller as the primary hypothesis, not as a settled winner. Compare it against feed-forward, recurrent-attention, domain-native graph/set encoders and specialist policies. Add explicit memory, search, world models and language only when measured failures justify them.

The objective is **verified transfer per unit of experience and compute**, not task count, fluent explanations or final-answer accuracy alone.

## 1. Operational definition of reasoning

For this programme, reasoning means controlled transformation of a problem representation under constraints:

- construct a representation of entities, relations, constraints and goals;
- select useful operations and typed arguments;
- preserve invariants across valid transitions;
- manage dependencies and intermediate state over multiple steps;
- detect invalid actions, contradictions, dead ends and stagnation;
- revise, backtrack or abstain when appropriate;
- halt only when an independent verifier confirms the goal;
- reuse procedures on held-out structures and compositions.

This is measurable and falsifiable. A system that memorises templates, exploits generator artifacts, receives future actions or delegates the strategy to a hidden solver has not demonstrated the intended controller capability.

## 2. Relevant research evidence

### Generalist neural algorithmic reasoning

Ibarz et al. (2022), A Generalist Neural Algorithmic Learner, study a single graph neural processor across multiple classical algorithms. This is direct precedent for a generalist processor, but its task families share a graph-oriented interface. It does not establish transfer to algebra, formal logic, language or open-ended planning.

The CLRS benchmark (Veličković et al., 2022) standardises trajectory-based evaluation across sorting, searching, dynamic programming, graph, string and geometry algorithms. It is a valuable reference for algorithm execution and size-OOD testing. Its limitation is scope: algorithm execution is one component of reasoning, and larger inputs do not by themselves test novel compositions or cross-domain transfer.

### Recurrence and memory

Universal Transformers (Dehghani et al., 2019) combine repeated self-attention updates with adaptive computation. This motivates recurrent refinement and learned computation depth, but does not prove it beats simpler policies on our tasks.

Recursive Algorithmic Reasoning (Jürß et al., 2024) adds a stack to a graph reasoner and reports improved DFS generalization to larger graphs. This supports testing stack memory for genuinely recursive/nested tasks, not adding external memory everywhere.

Recurrent Aggregators in Neural Algorithmic Reasoning (Xu & Veličković, 2024) report strong results on selected algorithmic tasks. The broader lesson is that inductive biases are task-dependent: permutation-equivariant aggregation suits unordered structures, while naturally ordered data may benefit from sequence-aware processing.

### Trajectory supervision and OOD generalization

CLRS-style trajectories make intermediate computation inspectable. OpenAI's process-supervision study (Lightman et al., 2023) reports benefits from supervising intermediate mathematical reasoning steps. However, imitation can teach one arbitrary trace rather than a reusable policy. Multi-solution tasks need multiple traces or valid-action sets.

Rodionov & Prokhorenkova (NeurIPS 2023) show that competitive neural algorithmic reasoning is possible without ground-truth intermediate supervision on selected CLRS tasks. Therefore, trajectory supervision is a baseline, not doctrine. Compare trace-supervised, outcome-only and verifier-guided training.

Causal regularisation for neural algorithmic reasoning (Bevilacqua et al., 2023) exploits invariance between inputs inducing identical intermediate computations and reports OOD gains. This supports training on structural invariants rather than relying only on more random samples.

### Compositionality and benchmark interpretation

Lake & Baroni's SCAN work (2018) shows that sequence models can handle some recombinations but fail systematic compositional splits. Random holdouts are therefore inadequate evidence of systematic generalization.

ARC-AGI evaluates adaptation to unfamiliar rule-induction tasks, but its own FAQ cautions that even a perfect score on one ARC benchmark is not proof of AGI. Our claims must likewise name the exact domains, test distributions, adaptation budget and resource budget.

### Search and verifier feedback

Li et al. (2024), Systematic Analysis of LLM Contributions to Planning, separate solver, verifier and heuristic roles and find models can be useful for evaluating intermediate candidates even when standalone plan generation is unreliable. Reinforced Neuro-Symbolic Planning (IJCAI 2025) uses symbolic constraint verification during search. These motivate verifier feedback and bounded search, with strict accounting of search nodes, environment transitions and verifier calls.

## 3. Architecture alternatives

| Candidate | Strength | Risk | Experimental role |
|---|---|---|---|
| Feed-forward policy | Simple, fast baseline | Shallow shortcuts; weak temporal bias | Mandatory baseline |
| Shared recurrent controller | Reuses one update rule across decisions | Sequential latency; hidden-state instability | Primary initial hypothesis |
| Recurrent attention | Global interaction plus iterative refinement | Cost and halting complexity | Main challenger |
| Set/graph/tree encoders | Preserve domain structure and invariances | No single encoder suits every domain | Domain-native encoders |
| Hierarchical controller | Explicit subgoals and temporally extended actions | Credit assignment and option termination | Long-horizon challenger |
| Stack/agenda memory | Suits recursion and pending subgoals | Unnecessary complexity or hidden solver | Targeted ablation |
| Neural-symbolic executor | Exact transitions and verifiability | Executor may do the reasoning | Core interface with leakage controls |
| Search-assisted controller | Alternative paths and recovery | Search may dominate performance | Bounded later-stage condition |
| Learned world model | Counterfactual rollouts | Model error compounds under recombination | Later research branch |
| Language-model controller | Flexible language prior | Token shortcuts, unverifiable steps, cost | Later interface, not first substrate |

## 4. Training alternatives

1. **Verified trace supervision:** stable initial policy learning; risks teacher bias and covariate shift.
2. **Valid-action sets / multiple traces:** avoids punishing alternative valid derivations.
3. **Outcome-only learning:** avoids arbitrary trace targets but creates sparse credit assignment.
4. **On-policy correction:** exposes the model to its own errors and state distribution.
5. **Verifier feedback:** supplies precise transition/goal signals; risks verifier exploitation if checks are weak.
6. **Bounded search/RL:** potentially useful after deterministic semantics and reward verification are established; count every operation.

Recommended sequence: supervised verified traces and valid-action sets; mixed on-policy correction/recovery; outcome/verifier-guided comparisons; bounded search only as a separately measured condition. Do not begin with large-scale RL.

## 5. Recommended first architecture hypothesis

Use domain-specific encoders to produce typed object/relation embeddings and a compact state summary. Feed these to a small shared recurrent controller. The controller emits a domain-scoped action and typed arguments, with optional subgoal and halt decisions. Keep transition execution and independent verification outside the neural model. Begin without external memory; test stack/agenda memory only on recursive or dependency-rich tasks.

This shares control mechanisms without forcing all domains into one symbolic representation or action ontology.

## 6. Falsifiable hypotheses

- **H1 Shared transfer:** joint shared-controller training improves or preserves held-out domain performance versus matched specialists, without unacceptable negative transfer.
- **H2 Recurrence:** recurrence improves long-horizon/depth-OOD success over feed-forward control at matched compute.
- **H3 Native structure:** set/graph/tree encoders improve structural and permutation OOD performance over flattened serialization.
- **H4 Recovery:** failure/recovery supervision improves recovery success and reduces loops.
- **H5 Verifier feedback:** independent feedback improves valid-trace success and calibration beyond imitation alone.
- **H6 Conditional memory:** stack/agenda memory helps nested or recursive tasks, but not necessarily fully observable short tasks.
- **H7 Distinct OOD axes:** size/depth extrapolation does not guarantee compositional or cross-domain transfer.

## 7. Decisions if hypotheses fail

If specialists consistently outperform shared control, reduce sharing to the interface/protocol. If recurrence does not improve frozen long-horizon tests, do not pay its latency. If search dominates success, report a search-assisted system and its full cost. If a heuristic solves the benchmark, retain it as a competence test and move to a harder task. If training fit is poor, diagnose data, representation and optimisation before interpreting OOD failure.

## References

- Ibarz et al. (2022), A Generalist Neural Algorithmic Learner. https://proceedings.mlr.press/v198/ibarz22a.html
- Veličković et al. (2022), The CLRS Algorithmic Reasoning Benchmark. https://proceedings.mlr.press/v162/velickovic22a.html
- Dehghani et al. (2019), Universal Transformers. https://research.google/pubs/universal-transformers/
- Jürß et al. (2024), Recursive Algorithmic Reasoning. https://proceedings.mlr.press/v231/jurss24a.html
- Xu & Veličković (2024), Recurrent Aggregators in Neural Algorithmic Reasoning. https://arxiv.org/abs/2409.07154
- Rodionov & Prokhorenkova (2023), Neural Algorithmic Reasoning Without Intermediate Supervision. https://proceedings.neurips.cc/paper_files/paper/2023/hash/a2370db7c99791ad5d9f3ef48ad6d464-Abstract-Conference.html
- Bevilacqua et al. (2023), Neural Algorithmic Reasoning with Causal Regularisation. https://arxiv.org/abs/2302.10258
- Lake & Baroni (2018), Generalization without Systematicity. https://proceedings.mlr.press/v80/lake18a.html
- Lightman et al. (2023), Improving Mathematical Reasoning with Process Supervision. https://openai.com/index/improving-mathematical-reasoning-with-process-supervision/
- Li et al. (2024), Systematic Analysis of LLM Contributions to Planning. https://arxiv.org/abs/2412.09666
- Shao et al. (2025), Reinforced Neuro-Symbolic Planning. https://ijcai.org/proceedings/2025/682
- ARC Prize, ARC-AGI FAQs. https://arcprize.org/faqs
- Chollet (2019), On the Measure of Intelligence. https://arxiv.org/abs/1911.01547
