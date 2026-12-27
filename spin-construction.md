# QS-010 — Four-dimensional constant-spectrum subspace in 5×16

There is a complex four-dimensional subspace in C^5⊗C^16 with common Schmidt weights (5,5,4,3,3)/20. More generally, for 0<u≤1/20, weights (1/5+u,1/5+u,1/5,1/5−u,1/5−u) are realized with environment 20 if u<1/20, and 16 if equality.

**Proof.** Let σ_x,σ_y,σ_z be the Pauli matrices; take five Hermitian Γ_i=(σ_x⊗I,σ_y⊗I,σ_z⊗σ_x,σ_z⊗σ_y,σ_z⊗σ_z). They anticommute and square to I. For x∈C⁴, q=x*x, g_i=x*Γ_i x real, T_ij=x*Γ_iΓ_j x−δ_ij q. Then T is pure imaginary skew (Hermitian). Write x=(s,t) with s,t∈C². First two g squares sum to 4|s*t|²; remaining three sum to (||s||²+||t||²)²−4|s*t|², by the direct Pauli identity Σ_a (s*σ_a s)(t*σ_a t)=2|s*t|²−||s||²||t||². Thus ||g||=q.

Let B(v)=Σ v_iΓ_i; B(g)²=q²I and x*B(g)x=q² imply B(g)x=qx. For v∈g^⊥ (real, then complex-linear extension), B(v)x belongs to −q eigenspace of B(g), which is two-dimensional since tr B(g)=0. Hence columns Γ_i x span ≤3 dimensions. Their Gram matrix qI+T has nullity ≥2; because T is pure imaginary skew, eigenvalues are ± paired, so spec(T)=(q,q,0,−q,−q).

Define Φ(X)_{ij}=u[tr(Γ_iΓ_j X)−δ_ij tr X]+δ_ij tr X/5. It is trace preserving and its pure-state outputs have the desired spectrum. In output-first Choi order J=(1/5+u) I_20−u WW*, where W vertically stacks Γ_i^T and W*W=5I_4. Indeed blocks for T are (Γ_iΓ_j)^T−δ_ij I, equal I_20−WW* (because Γ_iΓ_j anticommute off diagonal). Its spectrum (1/5+u)^{[16]},(1/5−4u)^{[4]} gives positivity and rank 16 at u=1/20. Choi factorization (QS-002) realizes the subspace with the stated environment count. ∎

This is a representative exact witness; it does not assert that every realization has n≥16, nor that underlying Clifford constructions are unprecedented. [Exact verifier](verify.py).
