# Cycle 010 — evidence review (provisional)

**Review date:** 2026-12-31  
**Research instruction:** `7a555fed16e43f5312ef88c1484cbc3f237177a5`  
**FFHQ repository:** `alphamax7/ffhq-diffusion-rs`  
**Latest FFHQ main observed during review:** `0d2ede618c04522b7a46330644c96a971f3e7a48`  
**Latest FFHQ parent:** `3fe0054f22dc4a498323a0731cd8e2ad4a84cc45`  
**Status:** implementation tests reported passing; confirmatory experiment not run; final closeout not yet justified.

## 1. User-run Windows test evidence

The pasted Windows output reports the following targeted release tests:

| Suite | Passed | Failed |
|---|---:|---:|
| `k2` | 11 | 0 |
| `k2_model` | 12 | 0 |
| `k2_cost` | 12 | 0 |
| `k2_audit` | 13 | 0 |
| `k2_final` | 12 | 0 |
| `k2_manifest` | 10 | 0 |
| **Total** | **70** | **0** |

The output also reports that `cargo run --release --bin k2 -- manifest --validate k2/CYCLE010_MANIFEST.json` succeeded, but the JSON printed by that validation is **schema version 1 / cycle 9**, with the old `frozen_pending_cycle_010_authorization` state. Later in the same log, `manifest --final --fill` writes a Cycle 010 manifest and prints SHA-256:

`963930a0df53757c665915a73be97615a8f86cb15d25462414de92ce9d331ce9`

The pasted output does not show a subsequent validation of that newly written manifest or a post-write repository status/commit. Therefore, the initial validation cannot be cited as validation of the final filled manifest.

## 2. Dataset generation and audit

Generation used `k2 gen --out k2data --seed 1`. The six primary splits were balanced:

| Split | Samples | Reachable | Unreachable |
|---|---:|---:|---:|
| train | 10,000 | 5,000 | 5,000 |
| val | 2,000 | 1,000 | 1,000 |
| test | 2,000 | 1,000 | 1,000 |
| val_len | 2,000 | 1,000 | 1,000 |
| test_len | 2,000 | 1,000 | 1,000 |
| stress | 2,000 | 1,000 | 1,000 |

Four adversarial slices were also generated, each with 2,000 samples and balanced classes: `adv_cycles`, `adv_branch`, `adv_highdeg`, and `adv_degmatch`. The output says all 1,000 positive examples in each slice carried its intended property.

The audit reports:
- BFS labels/distances and deterministic regeneration: zero mismatches on all six primary splits.
- Cross-split duplicates: zero duplicate graphs, zero duplicate queries, zero relabelled duplicates.
- Degree-statistics-only shortcut baseline: 0.500 accuracy on every primary split (majority baseline 0.500).
- Primary training split: **3 relabelled duplicates**.
- Adversarial slices: `adv_cycles` 5,719; `adv_branch` 1,746; `adv_highdeg` 27,920 relabelled-duplicate reports; `adv_degmatch` clean.

The audit states that 1-WL fingerprints only propose candidates and exact directed, colour-preserving backtracking isomorphism decides them. The pasted log does not include candidate IDs or individual verdict records, so the reported within-split duplicate counts cannot be independently inspected from this output alone. Cross-split leakage is not reported, but the within-split duplicates and their handling remain to be documented before any confirmatory interpretation. These counts are audit-reported candidate/duplicate counts; they should not be interpreted as unique affected-example counts without the detailed report.

Audit provenance command included `--commit 9fb5ddd`; this is an abbreviated value supplied to the command, not a full revision identity in the pasted evidence. The K2D1 format does not embed the generator seed or split label; the audit notes that seed 1 came from the generation command.

## 3. Training and statistical results

No training command or per-seed training report appears in the pasted output. The only statistics command shown is:

```powershell
python tools/k2_stats.py --pred-dir runs/pred --split test --out k2/stats_report.json
```

It reports:
- CLN-0 seeds: `[]`
- Looped seeds: `[]`
- Deep seeds: `[]`
- no paired seeds;
- decision: `NOT SUPPORTED`;
- only 0 seeds shared by all three families (minimum 5 required).

This is **not a negative model result**. It is an absence of confirmatory model evidence: no predictions from any architecture were found, so no accuracy, paired difference, confidence interval, or hypothesis test can be computed. The comment in the log saying “then 5 seeds x 3 families” is a shell comment, not evidence that those runs occurred.

## 4. Revision-binding problem

The pasted test binary reports build time `2026-12-31 14:24:43 UTC`. The latest FFHQ main commit observed during this review, `0d2ede618c04522b7a46330644c96a971f3e7a48`, was committed at `2026-12-31 17:29:59 UTC` and has parent `3fe0054f22dc4a498323a0731cd8e2ad4a84cc45`. That later commit changes the HighDegree adversarial-pair generator, adds an isomorphism backtracking step budget, and normalizes line endings for the manifest hash test.

Consequently, the pasted test output predates the latest observed FFHQ commit and **does not validate that latest revision**. The audit provenance value `9fb5ddd` also does not match the latest full main SHA. A fresh Windows run must record `git rev-parse HEAD` and show that it is the intended checked-out commit.

## 5. Current conclusion

**Cycle 010 is not complete and no architectural conclusion is supported.**

What is supported:
1. The pasted output reports 70/70 targeted K2 tests passing on the build it executed.
2. The primary data generation is balanced and its reported BFS/regeneration checks have zero mismatches.
3. The degree-statistics shortcut baseline is at chance on the six primary splits.
4. Cross-split duplicate checks report zero.
5. The audit flags within-split relabelled duplicates, including three in the primary training split and many in three adversarial slices.
6. No trained seeds or predictions are present in the statistics output.

What is not supported:
- that the latest FFHQ main commit passes the pasted test suite;
- that the final filled manifest was validated after writing;
- that the within-split duplicate reports have been resolved or dispositioned;
- that Gate A and Gate B have both been accepted;
- that any model was trained or evaluated;
- that CLN-0 is better, worse, or equivalent to either baseline.

The correct state is **provisional / blocked before confirmatory training**, not Outcome A and not yet a fully evidenced terminal Outcome B. The next required evidence is a fresh, revision-bound Windows test/audit/manifest run on the current FFHQ main, candidate-level duplicate disposition, and a complete Sarvam report. If the duplicate/integrity issue cannot be resolved within Cycle 010, close as Outcome B; do not create Cycle 011.

The separate historical BPE vocabulary mismatch (272 actual vs 300 expected) remains outside the K2 targeted suite and is not assessed by this pasted command.

**Finality:** Cycle 010 remains the final planned cycle. No Cycle 011 is planned.
