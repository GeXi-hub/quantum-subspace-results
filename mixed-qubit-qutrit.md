# QS-013 — Mixed-direction qubit–qutrit channels with prescribed Schmidt weights

**Theorem (explicit family, not a classification of all channels).** Let $\lambda_1>\lambda_2>\lambda_3>0$ with $\lambda_1+\lambda_2+\lambda_3=1$. Define $a=\lambda_1-\lambda_3$, $b=\lambda_1-\lambda_2$. Thus $a>b>0$. For $-\pi<\theta<\pi$ set

$$p=-b+(a-b)e^{i\theta},\qquad c=\sqrt{a-|p|^2/a},$$

$$A=\begin{pmatrix}\sqrt a&0\\0&\sqrt b\\0&0\end{pmatrix},\qquad
B=\begin{pmatrix}0&p/\sqrt a\\\sqrt b&0\\0&c\end{pmatrix}.$$

Then the map on two-by-two complex matrices

$$\Phi_\theta(X)=\lambda_1(\operatorname{tr}X)I_3-AXA^*-BX^TB^*$$

is a quantum channel exactly when

$$\lambda_1\lambda_3\ge 2b(a-b)(1+\cos\theta).$$

It has Choi rank six under strict inequality and rank five under equality. In all these cases the pure-state output weights are $(\lambda_1,\lambda_2,\lambda_3)$. In particular, if

$$\lambda_1\lambda_3\le4(\lambda_1-\lambda_2)(\lambda_2-\lambda_3),$$

then there is a **two-dimensional** complex linear subspace of $\mathbb C^3\otimes\mathbb C^5$ all of whose normalized pure states have those three weights. The inequality is a sufficient condition for existence, and is precisely the condition that a rank-five witness occurs within the displayed family. It is not asserted to be a necessary condition for all rank-five channels or subspaces.

**Proof of constant pure-state weights.** In the open angle interval, $|p|<a$, so $c>0$. The column Gram matrices are $A^*A=\operatorname{diag}(a,b)$, $B^*B=\operatorname{diag}(b,a)$, and $A^*B=\begin{pmatrix}0&p\\b&0\end{pmatrix}$. For $x=(z,w)^T$, $q=|z|^2+|w|^2$, write $R(xx^*)=(Ax)(Ax)^*+(B\bar x)(B\bar x)^*$. The trace is $(a+b)q$. The product of its two possible nonzero eigenvalues is the determinant of the two-vector Gram matrix:

$$ (a|z|^2+b|w|^2)(b|z|^2+a|w|^2)-|p+b|^2|zw|^2=abq^2.$$

Here $|p+b|=a-b$. Hence $R(xx^*)$ has weights $aq,bq,0$, and $\Phi_\theta(xx^*)$ has eigenvalues $\lambda_3 q,\lambda_2 q,\lambda_1 q$. The trace-preserving identity holds for all $X$ by the two column Gram matrices and $3\lambda_1-a-b=1$.

**Exact Choi criterion.** With unnormalized Choi convention $J(R)=\sum_{i,j} E_{ij}\otimes R(E_{ij})$, the transpose term is $(I\otimes B)F(I\otimes B^*)$ where $F$ swaps two factors of dimension two. Its isolated eigenvectors $|1\rangle\otimes B_1/\sqrt b$, $|2\rangle\otimes B_2/\sqrt a$ have eigenvalues $b,a$. These are orthogonal to the rank-one update vector $\sum_j|j\rangle\otimes A_j$. In the crossing plane spanned by $|1\rangle\otimes B_2/\sqrt a$, $|2\rangle\otimes B_1/\sqrt b$ the transpose term has matrix with diagonal zero and off-diagonal $\sqrt{ab}$. The update vector has coordinates $\bar p/\sqrt a,\sqrt b$ in that plane, remaining component of norm $c$ in the two-dimensional zero eigenspace. One zero eigenvalue stays untouched.

Let $\tau$ denote the characteristic-polynomial variable. The remaining three-dimensional block has characteristic polynomial (rank-one determinant identity)

$$
\tau(\tau^2-ab)-\tau\{\tau(|p|^2/a+b)+2b\operatorname{Re}p\}
-c^2(\tau^2-ab)
=(\tau-b)(\tau^2-a\tau-K),
$$

where $K=a^2-|p|^2=2b(a-b)(1+\cos\theta)$. Thus the six Choi eigenvalues of $R$ are $0,a,b,b,(a+\sqrt{a^2+4K})/2,(a-\sqrt{a^2+4K})/2$. As $\lambda_1>a>b>0$ and $K>0$, the sole possible nonpositive eigenvalue of $J(\Phi_\theta)=\lambda_1 I_6-J(R)$ is determined by the positive quadratic root. Positivity of the Choi matrix, equivalent to complete positivity by Choi's theorem, is exactly $\lambda_1(\lambda_1-a)\ge K$, as stated. Equality gives precisely one zero eigenvalue, strict inequality none.

If $\lambda_1\lambda_3\le4b(a-b)$, this positive product lies in the range of $K$ for the angle interval, so equality is attainable. Factor $J(\Phi_\theta)$ into its five rank-one Gram terms, reshape each vector to a $3\times2$ Kraus matrix $K_\alpha$, and form the coefficient matrix $M(x)=[K_1x,\ldots,K_5x]$. Then $M(x)M(x)^*=\Phi_\theta(xx^*)$, and trace preservation gives $\|M(x)\|_F^2=\|x\|^2$, so its image is a two-dimensional isometrically parameterized linear subspace. This proves the existence claim.

For example, $(\lambda_1,\lambda_2,\lambda_3)=(1/2,3/8,1/8)$ and $\theta=\pi/2$ give a rank-five channel. The accompanying exact verifier checks the full characteristic polynomial of its six-dimensional Choi matrix, the trace identity and the two-vector determinant identity, independently of numerical approximations.

### Sources and related models

This is the constructive mixed branch of the qubit–qutrit classification in Paper I R9. The complete classification of arbitrary channels, including uniqueness statements and global minimal environment dimensions, is not asserted in this record. Choi's complete-positivity criterion is classical [Choi (1975)](https://doi.org/10.1016/0024-3795(75)90075-0); decomposability of positive maps from qubits to qutrits is classical [Woronowicz (1976)](https://doi.org/10.1016/0034-4877(76)90038-0) and is not needed for this sufficiency proof. Related irreducibly covariant channel constructions include [Al Nuwairan (2013)](https://arxiv.org/abs/1306.5321) and [Chang et al. (2021)](https://arxiv.org/abs/2105.00709); in particular no novelty is claimed here for the standard Veronese/SU(2) rank-four channel at weights $(1/2,1/3,1/6)$. These works are related background, not evidence that every weighted mixed-direction channel above is already classified. A bounded literature comparison found no identical mixed-family complete-positivity statement; global priority remains unconfirmed.
