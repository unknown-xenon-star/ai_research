# R01 Minimal Pilot — Focused Research Review

**Date:** 2027-01-01
**Purpose:** Pre-run literature and methodology review for the reduced pilot.
**Status:** Pre-run review complete; experimental results are in the implementation report.

## 1. Relevant research

### Permutation structure

- Zaheer et al., *Deep Sets* (NeurIPS 2017): permutation-invariant functions for set inputs. https://proceedings.neurips.cc/paper/2017/hash/f22e4747da1aa27e363d86d40ff442fe-Abstract.html
- Lee et al., *Set Transformer* (ICML 2019): attention-based set encoders/decoders. https://proceedings.mlr.press/v97/lee19d.html

For this small comparison, a simple Deep-Sets-style encoder is sufficient; a Set Transformer is not required. IDs identify terms for execution but must not become numeric semantic features.

### Neural algorithmic reasoning and generalisation

- Ibarz et al., *A Generalist Neural Algorithmic Learner* (LoG 2022): shared processors across algorithmic tasks. https://proceedings.mlr.press/v198/ibarz22a.html
- Aggarwal, Jayalath and Jürß, *Rethinking Test Generalisation in Neural Algorithmic Reasoning* (LoG 2025 extended abstract): one selected test size may misrepresent size generalization. https://openreview.net/pdf?id=mX0tP6kivu

The pilot's one OOD size is not a generalization curve.

## 2. Methodological decisions retained

The pilot exposed atomic actions, used an independent verifier, excluded root/aggregate labels from policy inputs, tested larger term counts, randomized term order/opaque IDs and compared an ordered MLP with a permutation-aware set encoder. It included a handwritten balancing policy as a difficulty control.

The frozen specification also made explicit the four count buckets, independent coefficient sampling, rejection/distribution audits, deterministic teacher traces, mechanically enumerated candidate actions, equivalent pointer targets, separate teacher-forced/closed-loop metrics and strict claim limits.

## 3. Accepted limitations

- One OOD size cannot establish a scaling law.
- The task has a strong hand-coded solution.
- A single canonical teacher trace introduces teacher-policy bias.
- Aggregate-identity split isolation may create rejection bias.
- Four presentations per equation are correlated variants and count as one equation in the primary metric.

## 4. Interpretation rules

- Handwritten policy near 100%, neural policy weak: the benchmark is too easy for the heuristic to discriminate learned reasoning.
- Neural train fit high, test weak: bounded extrapolation failure, not evidence that all neural approaches fail.
- Neural test high across all presentations: evidence only for this bounded task.
- Similar MLP/set results: no evidence the set architecture adds value at this scale.
- A stronger set model under permutations supports only a task/representation-specific benefit.

## 5. Pre-run decision

The pre-run decision was to execute the minimal pilot without adding domains, architectures, curriculum or benchmark splits. This records the historical decision, not current project status.

## 6. Post-run findings

The completed report shows 14 integration tests passed; the reference solver and handwritten policy each solved 500/500 test equations; and all three seeds of both learned policies solved 0/500. High teacher-forced accuracy did not yield closed-loop success.

The handwritten baseline saturates this benchmark. The learned-policy failure is a pilot result, not a falsification of the broader shared-controller hypothesis.

**Single diagnostic recommendation:** measure teacher-forced action accuracy on states visited by the policies' own rollouts and compare it with reference-trajectory accuracy. This is a recommendation, not an authorized implementation task.

Full evidence: [R01_MINIMAL_PILOT_REPORT.md](https://github.com/alphamax7/ffhq-diffusion-rs/blob/main/R01_MINIMAL_PILOT_REPORT.md).
