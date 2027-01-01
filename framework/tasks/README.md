# Task Index

Execute one task per scheduled Sarvam run, in this exact order:

| Task | Objective |
|---|---|
| F00 | Inventory and evidence-based code audit; no implementation |
| F01 | Define module boundaries, migration strategy and compatibility rules |
| F02 | Introduce validated Tensor metadata and storage abstraction |
| F03 | Introduce explicit autograd graph and backward engine |
| F04 | Introduce Module, Parameter, named state and traversal |
| F05 | Standardize functional operations and shape contracts |
| F06 | Build reusable layers and model composition |
| F07 | Optimizers, gradient clipping and learning-rate schedulers |
| F08 | Dataset, sampler, batch and dataloader abstractions |
| F09 | Reusable trainer, metrics, callbacks and deterministic runs |
| F10 | Versioned checkpoints and state-dict serialization |
| F11 | Split CUDA/PTX backend and kernel registration cleanly |
| F12 | Migrate LLM, U-Net, JEPA and K2 without behavior regression |
| F13 | Add verified mathematics/reasoning data abstractions and generators |
| F14 | Implement a modular multi-domain reasoning architecture |
| F15 | Scale data/model and evaluate generalization/compute |
| F16 | Public API, examples and developer documentation |
| F17 | Final integration and technical audit |

A task may add subtask documents only if needed, but must not reorder or silently broaden the programme. Read the full task before editing.


## Final state

All tasks in this index have been processed. F00–F11 and F13–F17 are recorded VERIFIED; F12 is recorded CLOSED with its scope exception documented in the implementation repository. **The sequence is exhausted: there is no current task.** Do not restart F00 or create F18. Formal programme acceptance remains pending reviewer/user evidence; see `../PROGRESS.md`.
