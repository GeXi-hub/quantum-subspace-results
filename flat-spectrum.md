# Uniform positive Schmidt spectrum: existence, equivalence and extension

Notation: C(n,k) is the binomial coefficient, r is the complex dimension of the subspace, and s is the common Schmidt rank.

## QS-003 — Uniform-spectrum existence and LU classes

For Schmidt rank s and common positive weights 1/s, an r-dimensional subspace in C^m⊗C^n exists iff nonnegative integers a_0,...,a_{r−1} satisfy Σ a_j C(r−1,j)=s, Σ a_j C(r,j+1)≤m, Σ a_j C(r,j)≤n. Every multiplicity tuple gives exactly one local-unitary class, with zero padding.

**Proof.** Let L_j(x)u=x∧u from Λ^j C^r to Λ^{j+1}C^r. At unit x extend x to an orthonormal basis; exactly C(r−1,j) basis wedge vectors not involving x map isometrically, the rest vanish. Then M(x)=s^(−1/2) ⊕_j L_j(x)⊗I_{a_j} has the stated spectrum and support sizes. For necessity choose Frobenius-isometric M and T=√s M. The SVD gives T(x)T(x)*T(x)=||x||²T(x). Polarizing yields

    T(x)T(y)*T(z)+T(z)T(y)*T(x)=⟨y,z⟩T(x)+⟨y,x⟩T(z)

with inner product linear in the second variable. This is a Hilbertian JC*-triple homomorphism. Apply Bunce–Feely–Timoney, Theorem 5.1 ([arXiv:1007.1085](https://arxiv.org/abs/1007.1085), [journal DOI](https://doi.org/10.1007/s00209-010-0834-y)), whose universal TRO is the direct sum of rectangular exterior-power operator spaces above (descending-index convention converted by complementary wedge basis). Thus T factors through that direct sum by a ternary homomorphism π.

For images V_ab of rectangular matrix units in each block, V_ab V_cd* V_ef=δ_bd δ_ce V_af; hence each is a partial isometry, final projection depends only on a and initial projection only on b, distinct projections within respective families are orthogonal and all ranks are equal a_j. Choose a basis of the first initial space, carry it to final spaces by V_a1 and back to initial spaces by V_1b*V_11. This simultaneously puts images into E_ab⊗I_{a_j}. Mixed-block triple products vanish, so distinct blocks have orthogonal initial and final supports. The required dimensions and ranks follow.

For uniqueness let A=Σ_i M(e_i)M(e_i)*. Each j block has sum Σ L_j(e_i)L_j(e_i)*=(j+1)I; hence eigenvalue (j+1)/s has multiplicity a_j C(r,j+1), recovering a_j from A, invariant under change of parameter basis and local unitaries. ∎

The underlying TRO representation is BFT, not new. This record is its explicit equientangled existence and local-unitary application.

## QS-004 — Extension criterion

For a given QS-003 space with tuple a, extension by t dimensions with same rank and uniform spectrum is possible iff a tuple b for r+t fulfills the QS-003 inequalities and a_j=Σ_{ℓ=0}^t C(t,ℓ)b_{j+ℓ}.

**Proof.** Choose coordinates so original input is first C^r (possible because exterior powers are unitary-covariant); Λ^k(C^r⊕C^t)=⊕_ℓ Λ^{k−ℓ}C^r⊗Λ^ℓ C^t. Exterior multiplication by x in first C^r acts only on first factor and multiplicity in second is C(t,ℓ); after deleting zero supports restriction has exactly a. Conversely build b and transfer restriction by LU uniqueness. For t=1, a_j=b_j+b_{j+1}, so a tuple supported solely on one internal index 1≤j≤r−2 cannot extend even with arbitrarily many zero rows/columns. ∎

## QS-005 — Adjacent blocks sharp bound

For 0≤j≤r−2,

    (j+1)(j+2)m+(r−j)(r−j−1)n ≥ r(r+1)s.

For a kth block divide its left contribution by rank C(r−1,k), subtract r(r+1), and simplify to r(r+1)(k−j)(k−j−1)/[(k+1)(r−k)]≥0. Equality iff no padding and only indices j,j+1 occur.

Set (m,n,s)=u(C(r,j+1),C(r,j),C(r−1,j))+v(C(r,j+2),C(r,j+1),C(r−1,j+1)), u,v≥0 not both zero. Highest possible dimension is exactly r when u≠v and r+1 when u=v, with a unique LU class at maximum. Indeed equality fixes u,v uniquely by differing left/right ratios. Any r+1-dimensional extension restricted to r coordinates has an endpoint block leaving extra unused support, forbidden by equality; each interior block contributes two adjacent indices, so only b_{j+1} can occur and u=v. Conversely u=v permits that one block by Pascal identities, and the single internal-index extension obstruction excludes any further dimension. ∎

See [exact integer verifier](verify.py) and [replay log](verification.log) for bounded checks of these formulas, not a replacement for the analytic proof.
