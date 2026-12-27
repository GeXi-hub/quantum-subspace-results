# Constant-spectrum rank-three exterior-square subspaces

Schmidt weights here are the eigenvalues of the reduced density matrix, i.e. squared singular values of a coefficient matrix divided by its squared Frobenius norm. The following results classify the indicated exterior-square model, not all equal-entanglement subspaces.

Let $V=\mathbb C^4$, with its standard Hermitian structure, $L_xy=x\wedge y\in\Lambda^2 V$, and let $W\subset V$ have dimension 3 or 4. Consider $M(x)=CL_x$ for $x\in W$, where $C:\Lambda^2V\to\mathbb C^n$ is linear and every nonzero $M(x)$ has rank 3. Set $H=C^*C$.

**Normalization.** Write $q=x^*x$ and $F(x)=\operatorname{tr}(M(x)^*M(x))$. Each vector of signed three-column minors from any three output rows is proportional to $x$, since those rows annihilate $x$. If the minors are not identically zero, their components are $x_j$ times a common degree-two polynomial: this follows from $x_i c_j=x_j c_i$ and coprimality of independent coordinate polynomials. Take coordinates with $W=\langle e_1,\ldots,e_{\dim W}\rangle$ (unused components are zero). Cauchy–Binet gives $e_3(M^*M)=qG(x,\bar x)$. For constant normalized positive weights, $e_3(M^*M)=cF^3$ with $c>0$. Complexifying $x,\bar x$ as independent variables makes $q$ an irreducible bilinear polynomial (its matrix has rank at least two), hence $q\mid F$. By homogeneity $F=c'q$ with $c'>0$. Thus constant normalized spectrum is equivalent to constant unnormalized compression spectrum of $H$ on $E_x=x\wedge V$ for unit $x\in W$. Indeed, $L_x$ is an isometry on $x^\perp$ for unit $x$, with kernel $\mathbb Cx$.

No nonzero decomposable bivector can be in $\ker C$: a two-plane in $V$ intersects $W$ nontrivially and its decomposable element lies in some $E_x$ with $x\in W$. The converse holds too. In dimension four decomposability is equivalent to the square of the bivector vanishing in $\Lambda^4 V$; this homogeneous quadratic restricted to any complex two-dimensional linear subspace has a projective zero. Hence $\operatorname{rank}C\ge5$.

## QS-011 — Four-dimensional exterior-square model

**Theorem.** For $W=V$, the constant-spectrum condition holds if and only if, up to unitary coordinate change in $V$ and overall positive scale,

$$H=I_6+2(t-1)\omega\omega^*,\qquad \omega=(e_1\wedge e_2+e_3\wedge e_4)/\sqrt2,\qquad t\ge 1/2.$$

The three weights are $(1,1,t)/(2+t)$. The actual coefficient-matrix support is $5\times4$ when $t=1/2$ and $6\times4$ otherwise. In particular a four-dimensional subspace in $\mathbb C^4\otimes\mathbb C^5$ has common weights $(2/5,2/5,1/5)$. One can adjoin zero rows/columns or exchange the parties. The unweighted rank-three exterior-map model itself is not a novelty claim.

**Necessity.** Let $d\Lambda^2(X)(u\wedge v)=Xu\wedge v+u\wedge Xv$. For rank-one $xx^*$ this is $qP_{E_x}$. Constancy of the compression trace and real linearity on Hermitian $X$ give $\operatorname{tr}(Hd\Lambda^2(X))=c'\operatorname{tr}X$.

Use the conjugate-linear Hodge involution on $\Lambda^2V$ defined by the standard volume form. Its fixed real space has dimension six; $SU(4)$ acts there orthogonally via $\Lambda^2$. The image is $SO(6)$: it is connected and the differential is injective, since diagonalizing a skew-Hermitian generator with eigenvalues $i\theta_j$ gives pairwise sums $i(\theta_j+\theta_k)$, which vanish simultaneously only for the zero generator. Both Lie algebras have dimension 15. The induced operators of traceless Hermitian generators therefore give all purely imaginary antisymmetric Hermitian matrices in a real orthonormal basis. The trace identity forces $H$ to be real symmetric there. Diagonalize with an element of $SO(6)$ as $\operatorname{diag}(h_1,\ldots,h_6)$.

The wedge pairing is a complex symmetric bilinear form whose matrix in a real orthonormal Hodge-fixed basis is the identity. Each $E_x$ is a maximal totally isotropic space for it. If $u_1,u_2,u_3$ is a Hermitian orthonormal basis of $E_{e_1}$, its six real and imaginary parts multiplied by $\sqrt2$ form a real orthonormal basis, by $u_i^Tu_j=0$ and $u_i^*u_j=\delta_{ij}$. Given any pairing of the six coordinates, choose vectors $(f_i\pm if_j)/\sqrt2$ and signs so that the target real six-frame has the same orientation. Surjectivity onto $SO(6)$ gives some $E_x$ with these as basis. Its compression eigenvalues are $(h_i+h_j)/2$ on the three pairs.

Comparing squared traces for pairings differing by a swap among four distinct indices gives $(h_i-h_l)(h_j-h_k)=0$ for every four distinct indices. If two values differ the other four coincide; one of the differing pair must also equal the common value, since otherwise two disjoint unequal pairs could be selected. At least five values coincide. Their common value is positive because $H\succeq0$ and $\operatorname{rank}H\ge5$. Normalize it to one, with sixth value $2t-1\ge0$. The real vector $\omega$ can be chosen as the exceptional eigenvector by the same surjection.

**Sufficiency.** The displayed $H$ is positive semidefinite; its kernel, if nonzero, consists of multiples of the nondecomposable $\omega$. Also

$$L_x^*\omega=(-\bar x_2,\bar x_1,-\bar x_4,\bar x_3)^T/\sqrt2,$$

of squared norm $q/2$. The compression to $E_x$ for unit $x$ thus has eigenvalues $1,1,t$. Choose any Gram factor $C$ of $H$ with precisely $\operatorname{rank}H$ rows. Its row support is precisely $\operatorname{ran}C$, because all $x\wedge y$ span $\Lambda^2V$; the column support is all $V$ because $\bigcap_{x\ne0}\ker M(x)=0$. The map $x\mapsto M(x)$ is injective, giving the four-dimensional subspace. For fixed party orientation the common spectrum determines $t$ (the repeated and exceptional weights distinguish it unless all are equal); the normal form therefore gives a unique local-unitary class in this model.

## QS-012 — Three-dimensional exterior-square model

**Theorem.** For $W=\langle e_1,e_2,e_3\rangle$, decompose $\Lambda^2V=\Lambda^2W\oplus(W\wedge e_4)$. The normal forms, up to unitary coordinate change preserving $W$ and positive scale, are

$$H_I=\operatorname{diag}(I_3,tI_3),\quad t>0;\qquad H_{II}=I_6+2(t-1)\omega\omega^*,\quad t\ge1/2.$$

Both have weights $(1,1,t)/(2+t)$. The first has support $6\times4$; the second has support $5\times4$ at $t=1/2$ and $6\times4$ otherwise. The families coincide at $t=1$ and are otherwise inequivalent at fixed party orientation.

**Proof.** Use coordinates $(e_2\wedge e_3,e_3\wedge e_1,e_1\wedge e_2)$ on the first summand, $(e_j\wedge e_4)_{j=1}^3$ on the second. Then $E_x=(\bar x)^\perp\oplus\mathbb C x$ for unit $x\in W$. Write

$$H=\begin{pmatrix}R&B\\B^*&D\end{pmatrix},\quad Q=R^T.$$

The first compression trace gives $D=Q+\delta I$ with real $\delta$. The second trace is

$$\operatorname{tr}R^2-2x^*Q^2x+(x^*Qx)^2+(x^*Dx)^2+2(x^*B^*Bx-|x^TBx|^2).$$

This follows by inserting the two projector blocks $I-\bar x x^T$ and $xx^*$ into $\operatorname{tr}(HP_{E_x}HP_{E_x})$. Set $S=(B+B^T)/2$. Homogenize, complexify by replacing $\bar x$ by independent $y$, and restrict to $q=y^Tx=0$. The constant trace identity gives

$$(y^TQx)^2=(x^TSx)(y^T\bar S y).$$

If $S=0$, then $Qx$ is proportional to $x$ for every $x$; $Q$ is scalar. The second trace identity forces $B^*B$ scalar. But $B$ is skew-symmetric of odd order and singular, hence $B=0$. Positivity and rank at least five make both scalar blocks positive, giving $H_I$.

If $S\ne0$, for generic $x$ we have $x^TSx\ne0$; thus the symmetric quadratic form $y^T\bar S y$ has rank at most one on the two-plane $y^Tx=0$. Were $S$ of rank at least two, a two-plane with nondegenerate restriction would exist (diagonalize the form by congruence). Nondegeneracy is open dense on two-planes, contradicting the generic restriction. Thus $S=s vv^T$ with $v$ unit. The identity on $y^Tx=0$ implies $Qx\in\operatorname{span}\{x,\bar v\}$ generically, and the corresponding polynomial identities hold everywhere.

A unitary coordinate change $U$ on $W$ acts as $\det(U)\bar U$ and $U$ on the two exterior summands. A phase on $e_4$ affects only the overall phase on the off-block. Choose coordinates sending $\bar v$ to $e_3$. The first two coordinates of $Qx$ are proportional to $(x_1,x_2)$ for every $x$; coefficient comparison gives a scalar upper-left two-by-two block and zero third-column entries in those two rows. Hermitian symmetry gives the remaining zeros. Hence $Q=aI+bE_{33}$, $S=sE_{33}$. At $q=0$ with $x_3y_3\ne0$ the complexified identity gives $b^2=|s|^2$, so $b\ne0$.

Substitution into the second trace identity for unit $x$ cancels the terms quadratic in $|x_3|^2$ and gives $B^*B+b(\delta-b)E_{33}=\mu I$. Write

$$ B=\begin{pmatrix}0&u&v_0\\-u&0&w_0\\-v_0&-w_0&s\end{pmatrix}.$$

Its (1,2) condition is $\bar v_0w_0=0$; equality of the first two diagonal entries gives $|v_0|=|w_0|$. Both vanish. The remaining diagonal condition gives $|u|^2=b\delta$. At $x=e_3$ the compression spectrum is $(a,a,a+b+\delta)$; at $x=e_1$ one eigenvalue is $a+b$. Since $b\ne0$, constancy forces $\delta=0$, then $u=0$. The only nonzero block of $H-aI$ on $e_1\wedge e_2,e_3\wedge e_4$ is

$$\begin{pmatrix}b&s\\\bar s&b\end{pmatrix},\quad |s|=|b|.$$

Unitary phases transform this into $2b\omega\omega^*$. Positivity and rank imply $a>0,a+2b\ge0$. Set $t=1+b/a$. This proves necessity. Sufficiency of $H_I$ is immediate by compression; of $H_{II}$ it follows by restriction of QS-011. The support assertions follow from $W\wedge V=\Lambda^2V$ and vanishing common right kernel.

For inequivalence, suppose $C'L_x=U_0CL_{Q_0x}V_0^*$ for physical unitaries $U_0,V_0$ and an invertible parameter transformation $Q_0$ on $W$. Taking kernels gives $V_0Q_0x\in\mathbb Cx$; comparing independent vectors and their sums forces $V_0Q_0x=\zeta x$ on $W$ for a fixed nonzero scalar. Exterior covariance and $W\wedge V=\Lambda^2V$ give $C'=\zeta U_0C(\Lambda^2V_0^*)$. Their Gram spectra must thus agree up to common scale. For $t\ne1$, the multiplicities in $H_I$ are $3,3$, while those in $H_{II}$ are $5,1$ (including possible zero), so equivalence is impossible. Within one family, normalized common weights determine $t$; at $t=1$ the normal forms coincide.

### References and scope

Paper I R9, exterior-square section, supplies these two classifications. The unweighted fixed-rank model has historical antecedents in M. D. Atkinson, [Primitive spaces of matrices of bounded rank. II (1983), pp. 306–315](https://www.cambridge.org/core/journals/journal-of-the-australian-mathematical-society/article/primitive-spaces-of-matrices-of-bounded-rank-ii/CF503103A29BB3E10A05B44A3E4DE05C) and R. Westwick's work on constant-rank spaces. The statements concern the more restrictive Hermitian constant-spectrum condition in an already known exterior model. See [Liu et al., arXiv:2612.03033](https://arxiv.org/abs/2612.03033) for low-dimensional equal-entanglement classification and [Bunce–Feely–Timoney, arXiv:1007.1085](https://arxiv.org/abs/1007.1085) for supporting operator-space background relevant to flat singular-value spectra. A bounded search found no identical weighted normal-form statement; this does not establish global priority.
