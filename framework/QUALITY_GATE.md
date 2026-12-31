# Quality Gate and Automatic Retry Policy

This policy is mandatory for every scheduled task F00–F17.

## Core rule
A task is not complete because the agent attempted it, produced code, wrote a report, or created a commit. It is complete only when every acceptance criterion in that task has objective evidence and an independent verification pass has found no unresolved blocking defect.

## Required execution loop
At the start of every scheduled run:

1. Read `framework/README.md`, this policy, `framework/PROGRESS.md`, and the current task file.
2. Read the latest implementation-repository state and inspect the task's previous work, if any.
3. Determine whether the current task is:
   - **NOT STARTED** — begin it;
   - **IN PROGRESS / FAILED / BLOCKED** — continue or repair the same task;
   - **IMPLEMENTED, NOT VERIFIED** — perform missing verification;
   - **VERIFIED** — re-check evidence against every acceptance criterion before advancing.
4. Never start the next task while the current task is not VERIFIED.

## Definition of VERIFIED
For each acceptance criterion, record:
- criterion identifier or exact wording;
- evidence (file/function/test/log/command);
- exact command executed;
- actual result, including counts and failures;
- whether the check ran locally, on GPU, or was not run;
- implementation commit SHA containing the change.

All required tests must pass. Hardware-dependent checks must either run on suitable hardware or remain explicitly unresolved; a skip is not a pass. Existing regressions, missing evidence, untested critical paths, unresolved TODOs affecting acceptance, or inconsistent documentation mean the task is not VERIFIED.

## Mandatory self-review
Before declaring completion, perform a separate review pass:
1. Re-read the task requirements and diff.
2. Check every acceptance criterion individually.
3. Inspect changed code for correctness, error paths, ownership/lifetime, numerical behavior and compatibility.
4. Run the required tests from a clean/reproducible state where practical.
5. Check that no tests were deleted, weakened, ignored or bypassed.
6. Check that unrelated functionality and frozen research artifacts were not changed.
7. Review the report for unsupported claims and distinguish tested facts from assumptions.

Do not use the same implementation summary as proof of correctness. Produce a verification checklist with PASS/FAIL/NOT RUN per criterion.

## Retry behavior
If any criterion is FAIL or NOT RUN:
- Keep the same task as Current task.
- Set its status to `IN_PROGRESS` or `BLOCKED` and explain why.
- Record what failed, the evidence, and the precise repair required in the progress log.
- On the next scheduled invocation, re-read the current task and progress log, then repair or complete the missing verification before doing anything else.
- Do not repeat already-passing work unnecessarily; preserve valid evidence and focus on unresolved items.
- Retry until all criteria pass, or until a genuine external blocker requires user action.

A blocked task must not be marked complete. State the exact required user action or missing hardware/access. Do not silently advance.

## Progress pointer transaction
The task pointer is the workflow lock:
- Update the implementation repository first and push its task commit.
- Verify the pushed commit SHA and relevant files.
- Then update this repository's `framework/PROGRESS.md` with status VERIFIED, evidence, commit SHA, tests and next pointer.
- If either repository update fails, do not advance.
- Only one task may be completed per scheduled run.

## Anti-gaming rules
- Never mark tests as passed based on compilation alone.
- Never replace a failing test with a weaker test without explicit approval.
- Never remove functionality to satisfy a task.
- Never claim GPU validation from CPU-only execution.
- Never claim a benchmark improvement without measured baseline and candidate results on documented hardware.
- Never fabricate output, hashes, commits, or repository state.
- If acceptance criteria are ambiguous, document the ambiguity and ask for clarification rather than inventing a pass condition.

## Required end-of-run report
Return:
1. Task ID and status: NOT STARTED / IN PROGRESS / VERIFIED / BLOCKED.
2. Work performed.
3. Acceptance checklist with PASS/FAIL/NOT RUN and evidence.
4. Exact commands and test results.
5. Implementation commit SHA and push confirmation.
6. Remaining defects/blockers.
7. Progress pointer value before and after.
8. Explicit statement: "No subsequent task was started."

The scheduled task must always select work from the current pointer, never from memory or an assumed sequence position.
