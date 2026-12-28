# Finite spectrum feasibility and explicit critical-dimension constructions

Research record date: 28 December 2026. Recovered from Papers II and III R10. These are exact statements with scoped proof obligations; no worldwide priority claim.

## QS-018 — Finite Gram feasibility criterion

Let (r,s\ge2), let the positive Schmidt weights λ_i have sum one, and put \(S_0=\operatorname{diag}(\sqrt{\lambda_i})\), \(k=s(r-1)\). An r-dimensional complex linear subspace of \(\mathbb C^m\otimes\mathbb C^n\) with this normalized spectrum exists precisely as follows (m,n >= s).

Choose complex s-by-s matrices A_i for i=2,...,r whose diagonal blocks for equal weights vanish. Choose positive semidefinite Hermitian k-by-k matrices B,C, partitioned into s-by-s blocks indexed by 2,...,r. For x in C^r set

- A(x) = x_1 S_0 + sum_{i>=2} x_i A_i;
- B(x) = sum_{i,j>=2} conj(x_i) x_j B_ij;
- C(x) = sum_{i,j>=2} x_i conj(x_j) C_ij;
- q = sum_i |x_i|^2;
- f(t,x) = det [[I_s+t C(x), -t A(x)], [A(x)*, I_s+t B(x)]].

Require the polynomial identities [t^j] f = e_j(lambda) q^j for j=1,...,s+1, where e_j is the elementary symmetric polynomial and e_{s+1}=0. Let P be the componentwise-minimal feasible rank pairs (rank B,rank C).

**Criterion:** existence holds iff some (u,v) in P satisfies m >= s+u and n >= s+v. P is symmetric under exchange and has at most k+1 elements. For algebraic positive weights, P can be computed by finite exact polynomial arithmetic and sign determination. This is an effective characterization, not a claim of a practical general closed-form answer.

**Proof.** Represent the subspace by a Frobenius-orthonormal basis M_i and apply two unitary changes of coordinates so M_1 is S_0 in its upper left s-by-s block and zero elsewhere. Every M_1+z M_i has rank at most s. The coefficient of z in each bordered (s+1)-minor of M_1+z M_i is det(S_0) times the corresponding bottom-right entry of M_i, so M_i = [[A_i,D_i],[E_i,0]]. The derivative of the positive spectral projection equation for M_1+zM_i, compressed to an eigenspace of S_0^2, shows the corresponding block of A_i vanishes: taking real and imaginary z separately yields A_i+A_i*=0 and A_i-A_i*=0 on that block.

Set B_ij=E_i*E_j and C_ij=D_i D_j*. These are Gram matrices of ranks <=m-s and <=n-s. With E=sum x_i E_i and D=sum x_i D_i, the two Gram polynomials are E*E and DD*. Schur complementation of I+t MM* in its lower block gives
det(I+t MM*) = det(I+t E*E) det(I+t DD*+t A(I+t E*E)^(-1) A*).
The second equality to f follows by Schur complementation of the 2s-by-2s displayed determinant. The identities initially hold for t near 0 and then as polynomials. This proves necessity.

Conversely, factor B and C as Gram matrices and recover E_i and D_i in dimensions m-s and n-s, padding zeros. The same determinant identity applies. The coefficient s+1 is zero, so at most s eigenvalues of MM* are positive (all are nonnegative). The first s coefficients then fix every positive eigenvalue to q lambda_i including multiplicity. In particular j=1 gives ||M(x)||_F^2=q, making the map isometric and its image r-dimensional. This establishes sufficiency. Transposing all basis matrices interchanges the rank coordinates; the rank pairs lie in {0,...,k}^2, and an antichain has at most k+1 members. Disjoint row blocks realize (0,k) and their transposes realize (k,0).

**Exact decision step.** For a proposed upper rank pair (u,v), factor B=ZZ*, C=WW* where the factors are k-by-u and k-by-v (zero columns allowed), and write all free real coordinates as y in R^nu. The sum F(y) of squares of the real and imaginary polynomial coefficient discrepancies in the displayed identities is nonnegative of degree <=4(s+1). Its sublevel sets are compact: the |x_i|^2 coefficient at j=1 controls ||A_i||_F^2 + tr B_ii + tr C_ii, hence every entry of the Gram factors. Thus if F has no zero its minimum is strictly positive. If nu=0 test F directly.

Choose h=4(s+1)+1. The polynomial F+epsilon^2 sum_i y_i^(h+1) has a global minimum, and if F has a zero y0, its minimum gives a critical point with F<epsilon for sufficiently small positive epsilon (bound by epsilon^2 sum_i (y0_i)^(h+1)). Conversely F<epsilon is impossible for sufficiently small epsilon if F has no zero. The critical equations are partial_i F+(h+1)epsilon^2 y_i^h=0. Their pairwise-coprime leading monomials y_i^h under a graded order give a Groebner basis over R(epsilon), with quotient monomial basis y_i exponents <h.

For g=epsilon-F, define the symmetric trace matrix T_g with entries tr(m_{g b b'}) in that monomial basis, where m denotes multiplication in the quotient. For a fixed small positive epsilon its signature is the sum of signs of g at distinct real solutions: decompose the complexified algebra into local Artinian factors, on which multiplication has trace equal to local dimension times evaluation. Each real root contributes one sign (nilpotent directions lie in the radical); each nonreal conjugate pair contributes opposite signs or zero. Hence sig(T_g)+sig(T_{g^2}) counts twice the real roots where g>0. This is positive exactly when the proposed rank upper bounds are feasible. Exact signs for sufficiently small epsilon are obtained from the first nonzero Laurent coefficients of the characteristic polynomials; the trace matrices are real symmetric, so their real positive and negative roots are counted by Descartes' rule after removing zero roots. Each feasibility test depends only on the weights; monotonicity allows the frontier to be traced with at most 2k+1 tests. For arbitrary real weights this is a finite sign characterization with exact input arithmetic, not a numerical oracle.

**Prior art and scope.** The general multivariate Hermite method is established, not claimed new (Oleksiyuk, [arXiv:2510.23897v2](https://arxiv.org/abs/2510.23897v2)); bounded-rank space theory and the classical semialgebraic decision framework are also prior art. The fixed-size two-Gram formulation and rank frontier above are the research record. It does not claim an explicit classification of all LU classes.

## QS-019 — Explicit critical and subcritical Choi constructions

For r-dimensional input, a completely positive trace-preserving map whose pure-state output spectrum is fixed yields an r-dimensional linear subspace with the same spectrum, by its Stinespring isometry. Its least environment for the specified map is the rank of its Choi matrix (Choi 1975). The following constructions are exact, including all listed rank boundaries; no assertion that these are all maps or globally optimal environments is made.

Let r>=3, P=r(r+1)/2, B=r(r-1)/2; a,b,c are positive and the indicated weights sum to one. For output dimension r, let J be a real skew-symmetric orthogonal matrix if r is even. The map
Phi(X)=b tr(X) I+(a-b)X+(c-b)J X^T J*
has pure-state weights (a,b repeated r-2 times,c), since x and J conj(x) are orthogonal. Its Choi spectrum is c with multiplicity P, 2b-c with multiplicity B-1, and 2b-c+r(a-b) with multiplicity 1. Thus the latter two numbers must be nonnegative, and the least environment for this map equals the sum of the positive multiplicities. The specialization c=a realizes two repeated distinguished weights. The unmodified depolarizing and transpose-depolarizing families are prior work. The spectrum follows from the flip F on C^r tensor C^r, its +/- eigenspaces of dimensions P,B, and the rank-one update by vec(I), whose norm squared is r. The conjugated flip (I tensor J) F (I tensor J*) acts on vec(I) by -1.

For output dimension r+1 and positive rank r, let Vx=(x,0) and e the last standard vector. There are these explicit maps:

1. For all r, Phi(X)= b(tr X I - V X^T V*)+(c-b)tr(X) ee*, with spectrum (b repeated r-1 times,c,0). Its Choi rank is P.
2. For even r use U=VJ. Add (a-b) U X U* to the preceding map, giving spectrum (a,b repeated r-2 times,c,0). This map is CP iff r a >= (r-2)b. Its Choi rank is P-1 at equality, P otherwise.
3. For odd r let J act on C^(r-1) and use U(x',x_r)=(Jx',0,x_r). Use Phi(X)=b(tr X I - V X^T V*)+(a-b) U X U*. Its spectrum is (a,b repeated r-1 times,0). It is CP iff (r+1)a >= (r-1)b; Choi rank is P-1 at equality, P otherwise.

**Proof.** In all cases Ux is a unit vector orthogonal to V conj(x) for unit x. In the even case it is also orthogonal to e. Consequently the pure-state weights are exactly as stated and the map preserves trace. The Choi matrix of the baseline is D=b(I-F) direct sum c I_r (take c=b in branch 3). Its support has dimension B+r=P. Branch 2 is a rank-one update D+(a-b)ww* with w=vec(U) wholly in the antisymmetric sector and squared norm r. The only changed positive eigenvalue is 2b+r(a-b), proving the formula. In branch 3, w has squared component norms r-1 in the antisymmetric sector and 1 in the last-coordinate sector. On the support of D it is positive definite, so congruence by D^(-1/2) shows positivity iff 1+(a-b)((r-1)/(2b)+1/b)>=0; equality reduces the support rank by one. This yields the stated rank and proves existence by the Stinespring construction. In the odd equality case the map is the restriction of the even (r+1)-dimensional antisymmetric construction with the kernel-line transpose coefficient zero and the same Choi rank P-1; the associated subspace therefore extends by one input dimension.

**Prior art and scope.** The transpose-depolarizing channel and antisymmetric projector are classical ([Werner–Holevo 2002](https://arxiv.org/abs/quant-ph/0203003)); the two-direction skew-unitary construction belongs to the projection-preserver framework ([Plevnik, 2026](https://doi.org/10.1016/j.laa.2026.04.007) and correction). The exact weighted CP, rank-boundary and extension formulas are recorded here, without claiming the underlying channel constructions or their standard subcases as new. Compare QS-014 for an already registered different, two-dimensional input optimization. The full critical-dimensional necessity classifications of R10, including their topological and quadratic-form dependencies, are not asserted by this entry.
