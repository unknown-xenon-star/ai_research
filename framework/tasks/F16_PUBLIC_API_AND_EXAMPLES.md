# F16 — Public API and Examples

## Objective
Make the framework usable by another developer without reading internal source.

## Deliverables
- Crate-level module docs and API guide.
- Getting started: device discovery, tensor creation, operation, model, loss, backward, optimizer step.
- Examples for MLP, decoder block, math task and graph reasoning.
- Device/backend capability table with unsupported features stated plainly.
- Error handling and shape/layout conventions.
- Dataset and trainer examples.
- Checkpoint save/load and resume example.
- Migration guide from legacy APIs.
- Performance guidance covering host/device transfers, synchronization and memory.
- Reproducibility instructions and tested toolchain versions.

## Acceptance
Examples compile and run where hardware permits; CPU-only examples are clearly identified; public API docs are internally consistent. Commit.
