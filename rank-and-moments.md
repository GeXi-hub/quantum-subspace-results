# Moment inequalities, multiplicity obstruction and symmetric-power examples

## QS-006 — Moment inequalities

Frobenius orthonormal M_i (i=1..r), common positive weights λ, A=ΣM_iM_i*, B=ΣM_i*M_i, p_k=Σλ_a^k. Then

    1/m+1/n ≤ (tr A²+tr B²)/r² = (r+1)p_2/r

with equality in the inequality iff A=rI_m/m and B=rI_n/n. Moreover

    tr A³+tr B³+2Σ_i tr(M_i* A M_i B) ≤ r(r+1)²p_3

with equality iff M(x)M(x)*M(x)=||x||²N(x) for a complex-linear matrix function N.

**Proof.** On unit complex sphere the second moments E x_i x̄_j=δ_ij/r and fourth moments E x_i x_k x̄_j x̄_l=(δ_ijδ_kl+δ_ilδ_kj)/[r(r+1)] follow from phase symmetry, permutation symmetry, and unitary invariance of (x_1+x_2)/√2 (for r=1 directly). Insert into E tr[(MM*)²]=p_2; Cauchy–Schwarz applied to eigenvalues of A,B gives bound and equality. For C(x)=MM*M, orthogonal projection in matrix-valued L² onto complex-linear functions has coefficients r E[x̄_i C(x)]=(AM_i+M_iB)/(r+1). Subtract its squared norm from E||C||²=p_3 to obtain the nonnegative deficit p_3−[tr A³+tr B³+2Σ tr(M_i*AM_iB)]/[r(r+1)²]. Deficit zero iff the continuous functions equal everywhere on unit sphere; homogeneity supplies the cubic identity on all inputs. ∎

## QS-007 — Multiplicity obstruction

For r≥2, Schmidt rank s and maximum positive weight multiplicity b, necessarily (m−s)+(n−s)≥b. Equality requires r(m−s)≤m and r(n−s)≤n.

**Proof.** All minors of size n−b+1 of M(x)*M(x)−μ||x||² I_n vanish for a weight μ of multiplicity b. Treat x and x̄ as independent complex variables; polynomial identity persists, giving rank(M(y)*M(x)−μ y*x I_n)≤n−b for all x,y. Taking nonzero orthogonal x,y and Sylvester’s inequality gives 2s−m≤rank(M(y)*M(x))≤n−b. At equality ker M(y)*⊆ran M(x); hence mutually orthogonal left kernels for an orthogonal input basis, each dimension m−s. Transpose to get right kernels of dimension n−s. Count them to obtain equality restrictions. ∎

## QS-008 — Sharp full-row-rank surplus

If m=s and r≥2, necessarily n≥s+b+r−2.

**Proof.** Fix nonzero x, W=ker M(x), dim W=n−s. Complexification as above implies for every 0≠y∈x^⊥, rank(M(x)M(y)*)≤s−b. Since M(y)* injective, its image meets W in dimension ≥b. Map CP^{r−2}×CP^{s−1}→CP^{n−1}, ([η],[z])↦[Σ_i η_i M_i*z] with η in conjugate of x^⊥. This is a linear projection of the Segre variety with center disjoint from the variety (full rank). Every fiber is finite: otherwise a positive-dimensional projective closed subset of a linear fiber would meet the center hyperplane in that fiber. The inverse image of P(W) projects surjectively onto CP^{r−2}, fibers of dimension ≥b−1. Therefore r+b−3≤dim ψ⁻¹(P(W))≤dim P(W)=n−s−1. In particular n=s+r−1 forces all positive weights distinct. ∎

The b=1 baseline is the classical determinantal-variety dimension bound ([Cubitt–Montanaro–Winter](https://arxiv.org/abs/0706.0705)), not a novelty claim.

## QS-009 — Optimal symmetric-power examples

For integer l≥2, s=C(l+1,2), Z=C(l+2,3), n=C(l+2,2), take weights j/Z of multiplicity l−j+1 (j=1..l). The minimum n admitting a three-dimensional subspace in C^s⊗C^n is C(l+2,2), and at that size maximum dimension is exactly three.

**Proof.** QS-008 gives n≥s+l+1 and excludes r≥4. To attain it take normalized monomial bases of Sym^{l−1} C³ and Sym^l C³, define C(x)e_γ=Σ_{i=1}³ x_i√(γ_i+1)e_{γ+e_i}, |γ|=l−1, M(x)=C(x)^T/√Z. This is symmetrized tensor multiplication by x multiplied by √l, so unitary covariance reduces spectrum calculation to x=e_1. Eigenvalues of C(e_1)*C(e_1) are γ_1+1; value j occurs l−j+1 times and sum is Z. Thus normalized common weights and full rank hold for every unit x; polarization gives Frobenius isometry and injectivity. Example l=3 yields three-dimensional (1,1,1,2,2,3)/10 spectrum in 6×10, impossible in 6×9. ∎

The existing creation-operator construction is attributed to [Werner](https://arxiv.org/abs/quant-ph/9804001) and [Lieb–Solovej](https://doi.org/10.1007/s00220-016-2596-9); optimality follows from QS-008.
