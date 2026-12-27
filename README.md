# Equal-Entanglement Quantum Subspaces

Constant Schmidt spectra · entropy rigidity · sharp dimension bounds · explicit constructions  
Curated by Xi Ge · [ORCID](https://orcid.org/0009-0009-3316-5622) · [Research portal](https://gexi-hub.github.io/)

A research register of finite-dimensional complex bipartite linear subspaces whose normalized nonzero vectors have the same entanglement. This initial collection distinguishes full Schmidt-spectrum conditions, uniform positive weights, rank/multiplicity bounds and explicit weighted-spectrum examples. It is not another AME or QMOA existence atlas.

## Representative results

| Record | Statement | Full proof |
|---|---|---|
| QS-001 | Constant entropy iff constant complete Schmidt spectrum | [Proof](entropy-and-dimension.md#qs-001--entropyspectrum-equivalence) |
| QS-002 | High-input fixed-spectrum rigidity and exact dimension/uniqueness in the stated regime | [Proof](entropy-and-dimension.md#qs-002--high-input-rigidity-and-exact-dimension) |
| QS-003 | Uniform positive Schmidt spectrum: existence iff an integer multiplicity tuple meets rank/support conditions; LU classes | [Proof](flat-spectrum.md#qs-003--uniform-spectrum-existence-and-lu-classes) |
| QS-004 | Exact binomial extension criterion for uniform spectrum | [Proof](flat-spectrum.md#qs-004--extension-criterion) |
| QS-005 | Sharp adjacent-block dimension bound | [Proof](flat-spectrum.md#qs-005--adjacent-block-sharp-bound) |
| QS-006 | Second and third moment inequalities with equality conditions | [Proof](rank-and-moments.md#qs-006--moment-inequalities) |
| QS-007 | Maximum Schmidt-weight multiplicity obstruction | [Proof](rank-and-moments.md#qs-007--multiplicity-obstruction) |
| QS-008 | Full-row-rank surplus bound n ≥ s+b+r−2 | [Proof](rank-and-moments.md#qs-008--sharp-full-row-rank-surplus) |
| QS-009 | Optimal three-dimensional symmetric-power examples, e.g. 6×10 | [Proof](rank-and-moments.md#qs-009--optimal-symmetric-power-examples) |
| QS-010 | Four-dimensional subspace in C^5⊗C^16, common weights (5,5,4,3,3)/20 | [Explicit construction](spin-construction.md) |

[Result register CSV](results.csv) · [Bounded source/coverage audit](COVERAGE.md) · [Exact verifier](verify.py) · [Replay log](verification.log) · [SHA-256 manifest](SHA256SUMS.txt)

**Scope:** ten grouped research records, not ten independent first discoveries. Existing Hilbertian TRO representation results, determinantal bounds and symmetric-power techniques are attributed to their original sources. The stronger classification or minimality claims outside the precise statements above are not asserted. Other manuscripts' reviewed text and proofs are not reproduced wholesale; additional results await stand-alone proof verification.

## Reproduction

Use Python 3 with SymPy (see requirements.txt). Run **python verify.py** with assertions enabled. The program independently checks 4,600 adjacent-binomial identities, 99 symmetric-power spectra, and the Clifford witness's exact Choi rank and polynomial norm identity. The analytic proofs above establish the general theorems; these are bounded regression and exact-certificate checks, not a replacement for the proofs.

Related results in the [comprehensive quantum combinatorial register](https://github.com/GeXi-hub/quantum-combinatorial-results) concern distinct structural models; no previous result is re-counted.

## Citation and licensing

Cite result ID and immutable commit. No separate Zenodo DOI yet. Original code MIT and original proof/data CC BY 4.0; third-party rights retained. [License scope](LICENSE-RESULTS.md) · [Citation](CITATION.cff) · [Research assistance](AI_ASSISTANCE.md).
