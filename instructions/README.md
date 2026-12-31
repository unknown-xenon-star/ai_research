# Edit and Test Handoff

Use this folder as the workflow contract between the coding AI and the reviewer.

1. The coding AI reads `AI_EDITING.md` before changing repository files.
2. It makes a small, scoped edit and adds regression tests.
3. It runs the commands in `TESTING.md`, or clearly states which commands it could not run.
4. The user runs the same tests locally and returns the exact output using `TEST_REPORT_TEMPLATE.md`.
5. The reviewer checks the source, test output, and protocol implications before approving the next milestone.

**Important:** A GitHub commit or a test file existing is not proof that the code works. A test is evidence only when it has actually been executed, and a passing unit suite does not establish the research hypothesis.
