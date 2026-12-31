# F08 — Dataset and DataLoader Abstractions

## Objective
Make data independent of model and trainer code.

## Required abstractions
Dataset length/get-item or streaming iterator; Sample; Batch; deterministic Sampler; seeded shuffle; batching; drop_last; optional prefetch only if justified. Keep file-backed data streaming so large corpora do not need to fit RAM.

## Domains
Support token sequences and supervised structured examples first. Preserve FFHQ image dataset format and K2 graph format through adapters. Design a typed task target interface so classification, next-token, regression and structured labels can coexist without erasing semantics.

## Reproducibility
Record dataset identity/hash, split, sampler seed, epoch/cursor, preprocessing config and generator version. Ensure train/validation/test isolation. Do not change frozen K2 data or protocol.

## Tests
Batch shapes, final partial batch, deterministic shuffle, resume cursor, malformed records, streaming bounds, label alignment, no cross-split mixing.

## Acceptance
At least token and one structured-data adapter work through common interfaces; image/K2 adapters have explicit migration plan. Commit and report.
