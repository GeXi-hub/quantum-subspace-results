# Equal-Entanglement Quantum Subspaces

Constant Schmidt spectra · entropy rigidity · sharp dimension bounds · explicit constructions  
Curated by Xi Ge · [ORCID](https://orcid.org/0009-0009-3316-5622) · [Research portal](https://gexi-hub.github.io/)

A research register of finite-dimensional complex bipartite linear subspaces whose normalized nonzero vectors have the same entanglement. This collection distinguishes full Schmidt-spectrum conditions, uniform positive weights, rank/multiplicity bounds and explicit weighted-spectrum examples. It is not another AME or QMOA existence atlas.

## 30 December — related verified supplementary results

[Rényi-order rigidity](https://github.com/GeXi-hub/quantum-combinatorial-results/blob/main/RENYI_ORDER_RIGIDITY.md) and [six-dimensional fixed-spectrum construction](https://github.com/GeXi-hub/quantum-combinatorial-results/blob/main/QS_SIX_DIMENSIONAL_SPECTRUM.md): constant-order rigidity and explicit existence in a 7-by-41 ambient space. No global minimum environment claim. The [fixed dated supplementary archive](https://doi.org/10.5281/zenodo.25791844) includes proof notes, exact programs and checksums. See the [central result register](https://github.com/GeXi-hub/quantum-combinatorial-results/blob/main/HISTORICAL_RESULTS_2026-12-30.md). Prior release counts and DOIs remain unchanged.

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
| QS-011 | Four-dimensional rank-three exterior-square model: weighted normal form and rank-five boundary | [Proof](exterior-square-rank-three.md#qs-011--four-dimensional-exterior-square-model) |
| QS-012 | Three-dimensional rank-three exterior-square model: two weighted normal forms | [Proof](exterior-square-rank-three.md#qs-012--three-dimensional-exterior-square-model) |
| QS-013 | Mixed-direction qubit–qutrit fixed-spectrum channel, exact CP criterion and rank-five witnesses | [Proof](mixed-qubit-qutrit.md) |
| QS-014 | Sharp minimum environment for two-dimensional input and two distinct positive Schmidt weights | [Proof](two-weight-qubit-optimum.md) |
| QS-015 | Exact spectrum and unique LU class at one total surplus dimension, m+n=2s+1 | [Proof](surplus-pencil-and-weighted.md#qs-015--sharp-classification-at-one-total-surplus-dimension) |
| QS-016 | Arithmetic-chain spectra at r=2, with sharp dimensions under a common-weight hypothesis | [Proof](surplus-pencil-and-weighted.md#qs-016--arithmetic-chain-spectrum-for-two-dimensional-input) |
| QS-017 | Weighted exterior-sum characterization by the cubic identity and orthogonal-input vanishing | [Proof](surplus-pencil-and-weighted.md#qs-017--weighted-exterior-sum-characterization) |
| QS-018 | Fixed-size two-Gram feasibility criterion and exact rank frontier for arbitrary positive spectra | [Proof](finite-gram-and-choi.md#qs-018--finite-gram-feasibility-criterion) |
| QS-019 | Explicit critical and subcritical weighted Choi constructions and sharp rank boundaries within the specified maps | [Proof](finite-gram-and-choi.md#qs-019--explicit-critical-and-subcritical-choi-constructions) |

[Gram and Choi verifier](verify_gram_choi.py) · [Recheck log](gram-choi-recheck.log) · [Exact pencil verifier](verify_surplus_pencil.py) · [Recheck log](surplus-pencil-recheck.log) · [Result register CSV](results.csv) · [Bounded source/coverage audit](COVERAGE.md) · [Exact verifier](verify.py) · [Replay log](verification.log) · [Rank-three verifier](verify_rank_three.py) · [Rank-three replay log](rank-three-verification.log) · [Two-weight verifier](verify_two_weight.py) · [Two-weight replay log](two-weight-verification.log) · [SHA-256 manifest](SHA256SUMS.txt)

**Scope:** nineteen grouped research records, not seventeen independent first discoveries. Existing Hilbertian TRO representation results, determinantal bounds and symmetric-power techniques are attributed to their original sources. QS-011–012 classify only the specified exterior-square models of known fixed-rank antecedents. QS-013 gives an explicit family and its exact complete-positivity condition, not global necessity or minimal environment dimensions. The stronger classification or minimality claims outside the precise statements above are not asserted. Other manuscripts' reviewed text and proofs are not reproduced wholesale; additional results await stand-alone proof verification.

## Reproduction

Use Python 3 with SymPy (see requirements.txt). Run **python verify.py** with assertions enabled. The program independently checks 4,600 adjacent-binomial identities, 99 symmetric-power spectra, and the Clifford witness's exact Choi rank and polynomial norm identity. Run **python verify_rank_three.py** for the increment: symbolic wedge and compression identities, the mixed pure-state determinant, its generic Choi polynomial, and an exact rank-five Choi witness. Run **python verify_two_weight.py** for QS-014’s exact Pauli-block spectra and singular Choi rank checks. Run **python verify_gram_choi.py** for exact complex determinant, polynomial pencil and Choi rank boundary checks. The analytic proofs above establish the general theorems and scoped classifications; these are bounded regression and exact-certificate checks, not a replacement for the proofs.

Related results in the [comprehensive quantum combinatorial register](https://github.com/GeXi-hub/quantum-combinatorial-results) concern distinct structural models; no previous result is re-counted.

## Citation and licensing

Cite result ID and immutable commit. No separate Zenodo DOI yet. Original code MIT and original proof/data CC BY 4.0; third-party rights retained. [License scope](LICENSE-RESULTS.md) · [Citation](CITATION.cff) · [Research assistance](RESEARCH_ASSISTANCE.md).
