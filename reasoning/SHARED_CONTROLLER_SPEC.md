# Shared Reasoning Controller Specification

**Status:** G0 research contract, version 0.1. Not implementation authorization.

## 1. Governing rule

Share control mechanisms and protocol, not a forced universal symbolic language. Algebra may retain a multiset/expression tree; CSP may retain variables, domains and constraints; planning may retain a graph/world state. Each adapter exposes a bounded typed view and maps selected actions to domain-native transitions.

The controller selects what to do. The adapter executes exactly the proposed primitive. It must not choose the full strategy, perform hidden search or supply future actions.

## 2. Component ownership

| Component | Responsibility | Prohibited shortcut |
|---|---|---|
| Task adapter | Parse input and construct native state | Choosing a complete solution strategy |
| State encoder | Encode visible state, goal and action schemas | Reading oracle labels |
| Shared controller | Choose action/arguments, subgoals, revision and halt | Directly mutating state or hidden search |
| Transition environment | Apply one selected primitive | Choosing next action or bulk solving |
| Trace recorder | Preserve all observations, actions, failures and costs | Dropping invalid attempts |
| Independent verifier | Check transitions, invariants and goal | Trusting executor booleans |
| Evaluator | Score capability axes and costs | Hiding domain regressions in one score |

## 3. Task envelope

Each task is versioned and serializable:

    TaskEnvelope {
      protocol_version, task_id, domain_id, domain_version,
      representation_version, initial_state, goal,
      action_schema, limits, observable_metadata
    }

Task IDs and metadata must be opaque with respect to the answer. Oracle labels, generator latent variables and future actions live in a separate private record.

## 4. Observation contract

At decision t, expose:

    Observation {
      domain_id,
      state_view: {
        objects, relations, values, constraints,
        resources, uncertainty
      },
      goal_view,
      action_descriptions,
      subgoal_state,
      history_summary,
      previous_feedback,
      budget_remaining
    }

The state view is a projection of native state, not a replacement. Each adapter documents exposed and omitted fields. Unknown values remain explicitly unknown; they are not silently converted to false, zero or empty.

## 5. Typed controller output

    ControllerOutput {
      decision: ACT | INTRODUCE_SUBGOAL | REVISE |
                BACKTRACK | HALT | ABSTAIN,
      action: { operation_id, typed_arguments } | null,
      subgoal: typed_goal_fragment | null,
      target_history_index: integer | null,
      confidence: optional_scalar
    }

Decision semantics:
- ACT: submit one domain action.
- INTRODUCE_SUBGOAL: add a well-formed typed subgoal.
- REVISE: replace or reorder current agenda/plan.
- BACKTRACK: return to an explicitly allowed observable checkpoint.
- HALT: claim completion; accepted only after independent verification.
- ABSTAIN: report unresolved, ambiguous or out-of-scope task.

A minimal first policy may support only ACT and HALT. Later capabilities must be introduced by separate experiments. Free-form explanation is diagnostic only, never the correctness target.

## 6. Transition and verifier feedback

Environment transition result:

    TransitionResult {
      status: APPLIED | INVALID_ARGUMENT | PRECONDITION_FAILED |
              RESOURCE_LIMIT | ENVIRONMENT_ERROR,
      new_observation,
      changed_entities,
      operation_cost,
      public_feedback
    }

Independent verification result:

    VerificationResult {
      status: VALID_NONTERMINAL | GOAL_VERIFIED |
              INVALID_TRANSITION | INVARIANT_VIOLATION |
              GOAL_NOT_MET | UNRESOLVED,
      violated_rule_ids,
      checked_claims,
      verifier_version
    }

Feedback must be informative enough to learn, but must not reveal the next action or complete solution. Compare coarse and detailed feedback variants.

## 7. Replayable trace

Record:
- task, protocol, adapter, executor and verifier versions;
- initial state digest;
- every observation actually shown to the policy;
- every controller proposal, including invalid proposals;
- transition result and post-state digest;
- verifier result;
- memory/agenda snapshots when enabled;
- environment, verifier, search and compute counters;
- terminal status and answer;
- provenance of teacher, policy, search or human actions.

Replay must reproduce deterministic states. Failed traces remain in the dataset.

## 8. Adapter methods

Every adapter conceptually implements:

1. parse(input) -> task or parse failure
2. initial_observation(task)
3. validate_action_schema(proposal)
4. transition(state, proposal)
5. observe(new_state, feedback)
6. verify_transition(old_state, proposal, new_state)
7. verify_goal(state, goal)
8. canonicalize(state)
9. deterministic serialize/deserialize
10. optional declared cost estimate

The verifier should be independently implemented from the transition code where feasible. Otherwise add second implementations, property-based checks, metamorphic tests and hand-specified cases.

## 9. Invariants

- IDs are opaque handles and encode no value, order, solution or trace position.
- Every action argument is typed and validated.
- Each action has explicit preconditions, effects and failure semantics.
- No primitive silently performs multiple unrelated operations.
- All budgets and external calls are explicit and counted.
- Adapters do not select among alternative actions.
- Verifiers check semantics independently.
- No shortest path, oracle aggregate, future action or hidden answer enters policy-visible input.

## 10. Progressive controller profiles

| Profile | Capability | Intended phase |
|---|---|---|
| P0 | state/goal to one typed action | encoder/action baseline |
| P1 | repeated action with updated state and halt | R01/basic control |
| P2 | progress monitoring, failure feedback, revise | recovery experiments |
| P3 | subgoal agenda/stack and prioritisation | nested/long-horizon tasks |
| P4 | adaptive compute, bounded search, abstention | later resource-aware planning |

Declare the profile for every result. Do not compare a P4 search-assisted system with P1 as an architecture-only comparison.

## 11. Policy-visible and oracle-only data planes

Maintain three separate planes:

- Policy-visible: task, current observable state, goal, action schemas, allowed feedback and budgets.
- Training-only: verified traces, alternative valid actions, outcome labels and difficulty labels.
- Oracle/private: solution, shortest path, hidden test labels, generator latent variables, verifier internals and future actions.

Enforce with schema allowlists, serialization audits and canary labels.

## 12. Recovery and halting

Recovery is an explicit controller decision: detect invalid action, contradiction, stagnation, loop or changed constraint; classify permitted feedback; revise/backtrack/create subgoal/choose alternative/abstain; execute and verify. The environment must not reveal the corrective action unless a corrective-hint condition is being tested.

Score correct verified halt, false halt, unnecessary continuation, budget exhaustion, justified abstention and unjustified abstention separately. Softmax confidence is not calibrated confidence.

## 13. Versioning and acceptance

Protocol versions are immutable once used in a frozen dataset. Any semantic change requires a version increment and new manifest. Before implementation, require deterministic serialization, type/ID rejection, transition precondition tests, independent corruption rejection, oracle-field exclusion, exact replay, operation accounting and synthetic examples for algebra, CSP and graph planning without flattening native structures.

Tensor encoding, action-head sharing, agenda representation and recurrence remain open experimental choices.
