# References and Source Register

These sources support design choices and benchmark context. They do not prove that CLN-0 will outperform either baseline.

## Architecture precedents

1. Dehghani et al. (2018), **Universal Transformers**. Recurrent self-attentive computation over sequence positions; a direct precedent for the shared full-sequence recurrent baseline.
   - https://arxiv.org/abs/1807.03819

2. Jaegle et al. (2021), **Perceiver: General Perception with Iterative Attention**. Uses asymmetric attention to distill large inputs into a latent bottleneck and iteratively process latent representations.
   - https://proceedings.mlr.press/v139/jaegle21a.html

3. Vaswani et al. (2017), **Attention Is All You Need**.
   - https://proceedings.neurips.cc/paper/2017/file/3f5ee243547dee91fbd053c1c4a845aa-Paper.pdf

## Algorithmic reasoning benchmarks

4. Veličković et al. (2022), **The CLRS Algorithmic Reasoning Benchmark**.
   - Paper: https://proceedings.mlr.press/v162/velickovic22a.html
   - Official repository: https://github.com/google-deepmind/clrs
   - Supports benchmark scope, algorithmic task design, BFS availability, sampler/spec API. CLRS BFS is secondary validation, not interchangeable with custom binary reachability.

5. Official CLRS repository README.
   - https://github.com/google-deepmind/clrs/blob/master/README.md
   - Supports algorithm list, model interfaces, and sampler construction. Pin a commit/version before using it.

## Graph representation and directionality

6. Geisler et al. (2023), **Transformers Meet Directed Graphs**, ICML/PMLR.
   - https://proceedings.mlr.press/v202/geisler23a.html
   - Supports the point that directed graph structure and edge direction can carry semantics. It does not prescribe our adjacency-row encoding.

## BFS background

7. TurboBFS (2022), **GPU Based Breadth-First Search (BFS) Algorithms in the Language of Linear Algebra**.
   - https://pmc.ncbi.nlm.nih.gov/articles/PMC9007172/
   - Describes BFS on directed and undirected unweighted graphs and its discovery/shortest-distance properties. The correctness proof in this repository is self-contained.

## Statistical evaluation

8. The seed-aware paired uncertainty procedure is a protocol requirement, not a result established by the architecture papers above. The final report must cite the exact hierarchical-bootstrap or mixed-effects method and software version actually used. Do not claim a formal statistical guarantee without specifying sampling assumptions.

## Citation discipline

For each substantive research claim, cite the primary paper or official implementation, state what it supports, distinguish source-backed facts from our deductions, and never cite a source as proof of a stronger claim than it establishes. Pin exact dependency versions and commit identifiers in the experiment environment lockfile.
