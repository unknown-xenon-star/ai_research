# Cycle 003 — Make the graph input encoder permutation-equivariant

**Status:** Ready for Sarvam  
**Target repository:** `alphamax7/ffhq-diffusion-rs`  
**Target branch:** `main`  
**Research source of truth:** `proof/claims-and-proof-status.md` (R3/R4), `proof/representation-and-models.md` §§1–3, and `findings.md` §§3, 15  
**Scope:** correct the input-encoder symmetry defect exposed by Cycle 002. Do not start large training runs or unrelated work.

## 1. Evidence

Current FFHQ head is `5aa03954344c687caa1ac142aa4225787eaf6403` (after Cycle 001 commit `3f928f50acc88e3717350171c264aa29c34bfd51`).

User-run tests at this head:
- K2 data tests: 11 passed.
- K2 model tests: 4 passed, 2 failed.
- `cln0_is_invariant_to_slot_permutation`: logits 0.436150 vs 0.497445; absolute difference 6.13e-2.
- `looped_is_invariant_to_slot_permutation`: logits 0.038050 vs 0.105823; absolute difference 6.78e-2.
- The helper consistency test passes, so the tested transformation of rows, adjacency columns, identity features, flags and mask is internally consistent.
- Finite-difference gradient tests and the tiny-batch overfit test pass.
- The full suite also has the previously reported unrelated BPE failure: vocabulary 272 vs expected 300. Do not modify BPE in this cycle.

The Cycle 002 commit explicitly records the defect: `H = silu(X W_e + b_e)` uses a dense, position-specific projection over adjacency and identity feature coordinates. Permuting node slots permutes those input coordinates, but the learned matrix `W_e` is not permuted or constrained accordingly. Therefore the encoder is not permutation-equivariant. The subsequent attention and invariant pooling cannot restore a symmetry already broken by the encoder.

## 2. Research decision

R4 remains OPEN. Do not mark it proved merely because the input representation contains identity one-hot features. Identity features establish row ownership; they do not make an arbitrary dense projection invariant to a simultaneous permutation of node rows and adjacency columns.

The current dense 67-to-d encoder is incompatible with the required exact symmetry. A correction to the input representation/encoder is necessary and **does change the implemented model definition**. Preserve the research comparison by ensuring CLN-0 and Looped Transformer receive the same graph information through the same permutation-equivariant input encoder.

## 3. Required design

Replace the position-specific dense projection of the flattened 67 feature vector with a graph-aware, permutation-equivariant input encoder.

Preferred interface:
- node features: source, target, active flags per node (3 values);
- directed adjacency relation: A[i,j] indicates edge i -> j;
- active-node mask;
- no learned absolute node-slot embeddings or position-specific weights.

The encoder must satisfy, for every node permutation matrix P:

`Encode(P F P^T, P m) = P Encode(F,m)`

where F denotes node flags, A is permuted on both axes, and m is the active mask. (More explicitly, the adjacency transforms as P A P^T and the node flags/mask as P F and P m.)

Use a shared, node-wise/equivariant graph operation. An edge-aware attention/message-passing encoder is acceptable if:
- node projections are shared across nodes;
- edge information is consumed as a pairwise relation, not as 32 unrelated fixed feature coordinates;
- masks and both adjacency axes are transformed consistently;
- no absolute slot index enters the computation.

Do not use a global sort, canonical node ordering, or fixed positional embeddings to force invariance. Do not use a symmetric sum of adjacency bits that discards destination identity/graph structure as the sole graph encoder.

The exact implementation may differ if Sarvam can prove its permutation-equivariance algebraically and test it. Before coding, briefly state the chosen equations and why they commute with node permutations. Then implement the smallest practical version shared by both models.

## 4. Data/API compatibility

- Keep the on-disk `K2D1` dataset format unchanged.
- It is acceptable to change the in-memory encoder/model API so adjacency is supplied as a separate `[L,L]` relation tensor alongside node flags and mask.
- Do not retain the 32 identity one-hot coordinates as ordinary inputs to a dense position-specific projection. They may remain as a debugging/serialization representation only if they are not used to break symmetry.
- Update both model forward/backward paths, training loader, tests and README consistently.
- Keep the same graph/query information for both models.

## 5. Required tests

1. **Encoder equivariance:** for a deterministic graph and nontrivial permutation P, compare encoded node states before and after applying P to node flags, both adjacency axes and mask. The transformed states must equal the original states permuted by P within a justified floating-point tolerance.
2. **CLN-0 invariance:** same model parameters, same graph/query, permuted node ordering; logits agree within 1e-4 (or justify a different numerical tolerance).
3. **Looped Transformer invariance:** same requirement.
4. **Permutation coverage:** include a permutation that moves active and inactive slots, and a directed graph with at least one edge and distinct source/target.
5. **Gradient checks:** retain and run finite-difference checks for both models after the input API/encoder change. Add a finite-difference check for any new trainable encoder parameters.
6. Keep graph-generator, encoding/oracle, and overfit tests. Do not weaken assertions or remove the existing invariance tests.

## 6. Scope restrictions

- Do not change graph generation, labels, split definitions, or the `K2D1` on-disk format.
- Do not change the CLN recurrent equations, latent count, recurrence count, optimizer, or training schedule except for necessary input-encoder integration.
- Do not add dependencies.
- Do not modify BPE.
- Do not start full pilot or multi-seed training.
- Do not claim R4 is proved until the new encoder and both models pass the permutation tests.

## 7. Validation

Run:

```bash
cargo test --release --test k2 --test k2_model -- --nocapture
cargo test --release -- --nocapture
```

Report exact output. The known BPE failure must remain separately visible if it persists. Eight ignored benchmark tests are not failures, but report them.

## 8. Acceptance criteria

- Encoder is mathematically permutation-equivariant by construction.
- Both models are graph-level permutation-invariant within tolerance.
- Existing gradient and overfit tests pass.
- The same equivariant input encoder and graph information are used by both models.
- No unrelated project files are changed.
- The report explicitly explains the model-definition change and any compatibility/API changes.
- No unsupported claim of a proof or empirical advantage is made.

## 9. Required Sarvam report

Return:
1. Chosen encoder equations and symmetry argument.
2. Summary and exact files changed.
3. API/data-flow changes.
4. Encoder equivariance and both model-invariance numerical results.
5. Exact test commands and raw outcomes.
6. Not tested.
7. Risks/open questions.
8. Commit SHA and branch.

**Next cycle is gated on the user's test output.**
