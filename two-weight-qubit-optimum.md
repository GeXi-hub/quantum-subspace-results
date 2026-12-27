# QS-014 — Sharp minimum environment for two weights and two-dimensional input

**Theorem.** Fix integers $a,b\ge1$, $d=a+b$, distinct positive numbers $\alpha,\beta$ with $a\alpha+b\beta=1$, and put $h=\min(a,b)$, $\kappa=\max(\alpha,\beta)/\min(\alpha,\beta)$. The least integer $n$ for which there exists a two-dimensional complex linear subspace of $\mathbb C^d\otimes\mathbb C^n$ having the same positive Schmidt weights $(\alpha^{[a]},\beta^{[b]})$ on every unit vector is exactly

$$N=\begin{cases}
2d,&1<\kappa<2,\\
2d-h,&\kappa=2,\\
2d-\lfloor h/2\rfloor,&\kappa>2.
\end{cases}$$

Existence holds precisely for $n\ge N$. The theorem concerns strictly positive weights and exactly two distinct values; the flat spectrum and general input-dimension cases are not part of this record.

**Channel reduction.** Choose an orthonormal basis of the subspace as coefficient matrices $M_1,M_2$ and define $\Phi(E_{ij})=M_iM_j^*$, so that $\Phi(xx^*)=M(x)M(x)^*$ for $M(x)=\sum_i x_iM_i$. This is a completely positive trace-preserving map $M_2\to M_d$. Conversely, factoring the Choi matrix of such a channel into rank-one terms and reshaping gives Kraus matrices $K_\nu$. The map $x\mapsto[K_1x,\ldots,K_sx]$ with $s=\operatorname{rank}J(\Phi)$ is an isometric parameterization, and a channel realized using $n$ columns has Choi rank at most $n$. Thus the desired minimum is the minimum Choi rank among pure-state constant-spectrum channels with the specified weights.

Exchange labels if needed so $\beta>\alpha$. Write $\Phi(X)=\alpha\operatorname{tr}(X)I+(\beta-\alpha)T(X)$. For each rank-one projection $P$, $T(P)$ is a rank-$b$ projection by the constant-spectrum condition. Conversely a complex-linear such $T$ is Hermitian preserving, and if $\Phi$ is completely positive, the trace identity for pure states extends linearly and makes it trace preserving. We now classify sufficient algebraic block structures for all such $T$ and compute the Choi ranks, without relying on the full literature classification.

**Anticommuting blocks.** Let $\sigma_i$ be the standard Pauli matrices for $i=1,2,3$. Every rank-one projection on $\mathbb C^2$ has form $(I+\sum_i x_i\sigma_i)/2$ for $x\in\mathbb R^3$, $\|x\|=1$. Put $H=T(I)-I$ and $B_i=T(\sigma_i)$. Projection preservation is equivalent to $(H+\sum_i x_iB_i)^2=I$. Taking $x=\pm e_i$ and $x=(e_i+e_j)/\sqrt2$ gives

$$HB_i+B_iH=0,\quad B_iB_j+B_jB_i=0\ (i\ne j),\quad B_i^2=I-H^2=:C.$$

The Hermitian $C$ commutes with every block operator and satisfies $0\preceq C\preceq I$. Split the output by its eigenvalues $t$. Write $u=(\alpha+\beta)/2$, $v=(\beta-\alpha)/2>0$. Using the unnormalized Choi convention and the Pauli basis identity, the Choi matrix on each output summand is

$$J=uI+v\left(I\otimes H+\sum_i\sigma_i^T\otimes B_i\right).$$

If $t=0$ then $B_i=0$, $H^2=I$; diagonalizing $H$ gives scalar constant blocks consuming a single $\alpha$ or $\beta$ weight. Each contributes Choi rank two.

If $t>0$, set $G_i=B_i/\sqrt t$. The Hermitian unitaries $G_1,G_2,G_3$ anticommute. Their product $Z=-iG_1G_2G_3$ is a commuting Hermitian involution. In the $Z=\epsilon I$ sector, choose an orthonormal basis of the $+1$ eigenspace of $G_3$, send it to its $-1$ eigenspace via $G_1$, and pair the vectors. In each pair $G_1,G_3$ are $\sigma_1,\sigma_3$, and $G_2=\epsilon\sigma_2$ by the product identity.

**Case $t=1$.** Here $H=0$ and the two signs give, on each two-dimensional output block, Choi spectra

$$u+3v,\ (u-v)^{[3]} \qquad\text{or}\qquad u-3v,\ (u+v)^{[3]}.$$

Indeed, the Pauli sum is $D=2\Omega\Omega^*-I_4$ with $\Omega=e_1\otimes e_1+e_2\otimes e_2$, or $2F-I_4$ with $F$ the swap. The first is strictly positive; the second is positive semidefinite exactly for $\kappa\le2$ and then singular only at $\kappa=2$, losing one Choi rank. Both consume one weight each of $\alpha,\beta$.

**Case $0<t<1$.** Put $G_0=H/\sqrt{1-t}$. It is a Hermitian unitary anticommuting with each $G_i$, thus it exchanges the $+1,-1$ eigenspaces of $Z$. Pairing each two-dimensional positive-sector block with its image under $G_0$ gives a four-dimensional output block with $G_i=\sigma_i\oplus(-\sigma_i)$ and $G_0$ exchanging the two halves. Upon reordering factors the operator in parentheses in $J$ becomes

$$\begin{pmatrix}\sqrt tD&\sqrt{1-t}I_4\\\sqrt{1-t}I_4&-\sqrt tD\end{pmatrix}.$$

Since $D$ has eigenvalues $3,-1,-1,-1$, this gives Choi spectra $u\pm v\sqrt{1+8t}$ once each and $u\pm v$ three times each. The trace of every direction matrix on the four-dimensional output block is zero; the rank-$b$ projection condition consumes two weights of each type on this block. A positive semidefinite Choi block is singular exactly at $t=((u/v)^2-1)/8$; this lies strictly between zero and one precisely when $\kappa>2$. At singularity it loses just one Choi rank.

**Optimality.** The decomposition exhausts all possibilities (for $t>0$, the explicit sector pairing gives an orthogonal direct sum; for $t=0$, diagonalization does). For a given ratio $\kappa$, positive semidefiniteness is blockwise and the only possible rank loss compared with $2d$ is:
- none for $1<\kappa<2$;
- one per two-dimensional block consuming one of each weight at $\kappa=2$, at most $h$;
- one per four-dimensional block consuming two of each weight for $\kappa>2$, at most $\lfloor h/2\rfloor$.

These upper limits on rank loss are attained by taking the maximum permitted number of the corresponding singular blocks, and using scalar constant blocks for the leftover weights. Each listed block satisfies the anticommuting identities, hence defines $T$ sending every Bloch projection to a projection of the indicated rank. The direct sum gives the required rank $b$ and completely positive $\Phi$. Normalization of the weights ensures trace preservation. The channel reduction now establishes the claimed minimum.

### Coverage

Paper I R9, theorem on arbitrary two positive multiplicities at two-dimensional input, supplies this sharp Choi-rank result. Its projection-preserver structure is related to [Plevnik (2026)](https://doi.org/10.1016/j.laa.2026.04.007), especially the two-dimensional input theorem, and must be read with the [correction to Theorem 4.5](https://www.sciencedirect.com/science/article/pii/S0024379526002144) (including the scalar trace summand). The elementary anticommuting proof above includes those scalar blocks explicitly and establishes the minimum-environment consequence, not a novelty claim for the underlying projection-preserver classification. The bounded search found no identical minimum-environment formula; worldwide priority is not asserted.
