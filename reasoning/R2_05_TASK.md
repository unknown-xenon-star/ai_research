# R2-05 — Explicit Working Memory and State Tracking

**Status:** Pre-authorized batch task; execute after R2-04  
**Implementation repository:** `alphamax7/ffhq-diffusion-rs`  
**Required branch:** `r2-05`, based on the completed `r2-04` branch

## Objective
Measure whether the model can maintain and update task-relevant information across a sequence, including information that is no longer present in the latest observation. This is a controlled working-memory experiment, not a language benchmark.

## Environment
Create a deterministic symbolic environment with entities, attributes, relations and events. A task presents an initial state followed by a sequence of updates, queries or actions. The correct answer depends on applying updates in order and retaining facts across intervening irrelevant events. Include overwrites, deletions, conflicting updates with explicit precedence, delayed queries, distractor events and entity renaming. Define closed-world/open-world semantics explicitly.

## Independent reference
Use a transparent state-transition engine and exact query evaluator. The reference must replay the event stream and compute answers without using the learned model. Provide hand-checkable cases and ensure generated labels are exact.

## Learned system
Compare (a) a compact recurrent/stateful model and (b) a feed-forward model receiving only a bounded recent window, where practical. State clearly what memory is carried between steps. No hidden state summary, future event, answer key or generator metadata may be provided. Evaluate online, one event at a time.

## Splits and baselines
Hold out longer event sequences, more entities, unseen relation combinations and longer delays between update and query. Include paired streams differing in one crucial earlier event. Compare last-observation, fixed-window, rule-based state tracker and learned systems. Randomize entity identifiers and irrelevant-event placement.

Report exact answer accuracy, sequence-level accuracy, accuracy by delay/depth, memory ablations and three-seed variation. Include counts and confidence intervals where meaningful.

## Required evidence
Commit generator, transition engine, evaluator, models, tests, reproducible command, report, JSON results, test output and commit hash on branch `r2-05`. Tests cover update ordering, overwrite/delete semantics, delayed recall, distractor invariance, renaming, split separation and online-only input. Run focused and R2 regression tests.

## Completion and scope
Demonstrate what is and is not retained as sequence length grows. Do not call this human-like memory or general intelligence. Do not begin R2-06 inside this task. Finish once and stop.
