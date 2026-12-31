# F10 — Checkpoints and State Serialization

## Objective
Create robust versioned model/optimizer/training-state serialization.

## Requirements
- State dict keyed by stable names, with shape/dtype metadata.
- Versioned format, magic bytes, endian policy and checksums.
- Atomic write via temporary file + rename.
- Model config separated from learned tensors.
- Optimizer moments, scheduler state, RNG state, step/epoch and data cursor.
- Strict validation on load; clear migration path for old checkpoint formats.
- Explicit device map on load; never serialize raw CUDA pointers.
- Partial load only through an explicit API with a report of missing/unexpected keys.

## Tests
Round-trip, corruption, truncation, checksum mismatch, wrong shape, missing/extra key, old-format compatibility and interrupted write behavior.

## Constraints
Do not break existing checkpoint readers. Keep legacy formats supported until migrated with parity evidence.

## Acceptance
New format is documented and tested; legacy checkpoints remain readable. Commit and report.
