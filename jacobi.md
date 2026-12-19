## 5. Choosing the coefficients

Let $r=\min(m,n-1)$. The symmetric tridiagonal matrix indexed by $0\le j\le r$ with diagonal $1+(m-2j)u$ and consecutive off-diagonal entries
$$
 \sqrt{(m-j)u(1-(j+1)u)}
$$
has top eigenvalue $\lambda$. Indeed multiply by $n$ and reverse indices. With $\alpha=|k-n|$, the diagonal becomes $2j+\alpha+1$ and the squared edge between $j-1$ and $j$ is $j(j+\alpha)$. For a leading block of size $b$ its monic characteristic polynomial is
$$
 F_b(x)=\sum_{l=0}^b(-1)^l b^{\underline l}
                     \binom{b+\alpha}{l}x^{b-l} .
$$
Check by substituting in $F_{b+1}=(x-2b-\alpha-1)F_b-b(b+\alpha)F_{b-1}$ with $F_0=1,F_1=x-\alpha-1$; the factorial is falling. At $b=r+1$ this gives exactly the nonzero-root factor in §1 after undoing the scaling: the coefficient at drop $l$ becomes $(-1/n)^l\binom kl n^{\underline l}$.

All edges are positive, so there is a positive top eigenvector. Rescale its coordinates by dividing the $j$th by the product of the first $j$ off-diagonal entries, giving positive numbers $b_j$ satisfying
$$
 \lambda b_j=b_{j-1}+(1+(m-2j)u)b_j+
                    (m-j)u(1-(j+1)u)b_{j+1} . \tag{4}
$$
Omit unavailable terms. This rescaling places 1 on the lower diagonal and the squared edges on the upper diagonal.

The coefficients are used as exact real numbers. Their ratios, not any rounded eigenvectors, enter the verification.
