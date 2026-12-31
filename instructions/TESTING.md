# Testing Instructions for the User

Run these checks after an AI edits files. Send the AI's change summary and the complete terminal output back so the implementation can be reviewed.

## 1. Open the repository

In PowerShell:

```powershell
cd path\to\ai_research
```

Replace the path with the actual location of your clone. Confirm:

```powershell
git status --short
git branch --show-current
```

Do not discard uncommitted changes.

## 2. Check Python

Use Python 3.10 or newer:

```powershell
py --version
```

If `py` is unavailable but `python` works, use `python` in the commands below.

## 3. Install the project in editable mode

From the repository root:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -e .
```

If the virtual environment already exists, do not recreate it; run the last two commands only.

## 4. Run the complete test suite

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

Record the entire output. In particular, report:
- number of tests run;
- failures and errors;
- skipped tests and their reasons;
- warnings.

A command that exits successfully but skips important tests is not automatically a complete pass.

## 5. Run syntax compilation

```powershell
.\.venv\Scripts\python.exe -m compileall -q src tests
```

No output normally means compilation succeeded. If it reports an error, copy the full traceback.

## 6. Check repository changes

```powershell
git diff --check
git status --short
git diff --stat
```

If the AI committed the changes already, inspect the latest commit:

```powershell
git log -1 --oneline
```

Do not commit or push unless you intend to.

## 7. Optional direct graph-core smoke test

Run this only if the edited project still exposes the documented API:

```powershell
@'
import random
from micromind.graph import bfs, generate_positive, encode_graph

item = generate_positive(12, 4, random.Random(123), 0.02)
assert bfs(item.adjacency, item.source, item.target) == 4

encoded = encode_graph(item, 32, random.Random(456))
assert len(encoded) == 32
assert len(encoded[0]) == 67
assert sum(row[-1] for row in encoded) == 12

print("BFS exact-distance check: PASS")
print("Encoder shape: PASS (32 slots x 67 features)")
'@ | .\.venv\Scripts\python.exe -
```

If the generator raises its documented rejection exception because a distractor shortened the path, that is a rejected sample, not necessarily a code failure. The test suite should nevertheless demonstrate that valid samples can be generated reliably.

## 8. What to send back

Copy this template into your reply and fill it in. Paste terminal output after it.

```text
Repository branch:
Latest commit:

Python version:

Editable install:
PASS / FAIL
Output:

Unit tests:
PASS / FAIL / PARTIAL
Tests run:
Failures:
Errors:
Skipped:
Full output:

Compileall:
PASS / FAIL
Output:

git diff --check:
PASS / FAIL
Output:

Smoke test:
PASS / FAIL / NOT RUN
Output:

Anything unexpected:
```

Also attach or paste the AI's edit summary and exact list of changed files.

## 9. What not to do

- Do not manually change code to make a test pass before sending the failure output.
- Do not remove or weaken a failing test.
- Do not hide skipped tests.
- Do not send only a screenshot if copyable terminal text is available.
- Do not share API keys, passwords, access tokens or other secrets.

The goal is to review the actual code and test evidence, then decide the next implementation step.
