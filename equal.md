## 14. From vanishing pinches to rigidity

Expanding the uncentered permutation sum on $s\le r$ distinct settings and using (15), compression to a fresh anchor $P$ gives $s!u^sP$. Indeed the group of terms with any nonempty centered support $D$ is a scalar multiple of $B_D$. These are the algebraic identities of [1] through order $r+1=\min(k,n)$.

We recall why this much suffices. Let $S$ be a selected sum on $j$ settings and $\mu_j=(1-u\partial_x)^j x^n$. By induction from zero, its determinant polynomial is $\mu_j^q$ and for every fresh $P=VV^*$ one has
$$
 V^*(xI-S)^{-1}V=\frac{\mu_j'(x)}{n\mu_j(x)}I_q .
$$
Given the determinant assertion for $j$, $S$ has at most $\min(j+1,n)$ distinct eigenvalues since $\mu_j$ has at least $(n-j)_+$ zeros at the origin. The resolvent is a polynomial of degree at most $\min(j,n-1)$ in $S$ by interpolation. To compress those powers, group words by their exact supports. Each proper support sum is obtained by inclusion-exclusion from powers of smaller sums, whose compressions are universal scalars by the earlier resolvent identities at infinity. A full-support term can occur only at power $j\le n-1$, where the algebraic identities apply. Hence the resolvent compression is scalar, independent of the chosen anchor outcome, and summing traces gives the displayed value.

Appending $P$ multiplies the determinant by the determinant of $I_q$ minus this compression, giving $\mu_{j+1}^q$ by the rank-$q$ determinant formula. Conversely the universal scalar compression identities imply all algebraic identities by taking powers at infinity and extracting the full support by inclusion-exclusion. Averaging its permutations gives the scalar $s!u^s$. See [2, §§3–4] for further detail.

Thus $M\le\lambda$ forces $M=\lambda$ and algebraic unbiasedness. An algebraic tuple conversely gives the same induction, proving equality. This proves the theorem once (13) is verified.
