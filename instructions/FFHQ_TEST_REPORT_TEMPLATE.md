# FFHQ K2 Test Report — Cycle 001

Copy this template after running the commands Sarvam provides. Paste raw terminal output; do not summarize away failures or skips.

```text
Cycle:
Repository: alphamax7/ffhq-diffusion-rs
Branch:
Commit tested:

Machine / GPU:
Rust version:
Cargo version:

Narrow K2 suite:
Command: cargo test --release --test k2 --test k2_model -- --nocapture
PASS / FAIL / NOT RUN:
Tests run:
Failures:
Ignored:
Full output:

Full suite:
Command: cargo test --release -- --nocapture
PASS / FAIL / PARTIAL / NOT RUN:
Tests run:
Failures:
Ignored:
Full output:

Build / runtime issues:
Unexpected warnings:
Anything else observed:

Do not include secrets, access tokens, or private credentials.
```

If the narrow suite fails, send that output first and wait for analysis before making manual code changes. If it passes, still run the full suite and report both.
