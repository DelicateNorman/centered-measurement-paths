## 15. Compactifying the test

Put $N=n-1$, $R=\max(m,N)$, $r=\min(m,N)$, $x=1/\sqrt R$ and $L=R$ if $m=r$, $L=\sqrt R$ otherwise. When $m=N$ either convention works with the corresponding formulas. The normalized root
$$
 \theta=(n\lambda-m-n)x
$$
is the top eigenvalue of the tridiagonal matrix with diagonal $-2l x$ for $0\le l\le r$ and squared edges $(r-l)(1-lx^2)$. It is nonincreasing in $x$ on the certification intervals by the Rayleigh principle, since a nonnegative top eigenvector can be used and all entries are nonincreasing.

For $l=r,\ldots,2$ use
$$
 D_l=\frac{n b_{l-1}}{\sqrt R\,b_l},\qquad
 H_l=\frac{n h_l}{L B_l'} .
$$
Substitution of (4) and §9 gives
$$
\begin{aligned}
 D_l&=\theta+2l x-\frac{(r-l)(1-lx^2)}{D_{l+1}},\\
 H_l&=\frac{\sqrt R}{L}D_l+\frac{n-l}{L}
        +\frac{(m-l)(n-l)}{R}\frac{H_{l+1}}{D_{l+1}^2}.
\end{aligned}
$$
Drop the final fraction in each line at $r$. The two occurrences of $n-l$ here are intentional: the eigenvector edge uses $n-l-1$ while (3) uses $n-l$ for the propagation from $R_l$ to $R_{l+1}$.

The test inputs are
$$
 \begin{aligned}
 d_l&=\frac nR\frac{H_{l+1}}{H_lD_{l+1}^2},
 &t_l&=\frac{n}{LH_l},\\
 j_l&=(m-l)d_l,
 &\chi_l&=1+\frac{R D_l^2}{(m-l+1)L H_l}.
 \end{aligned}
$$
Use $d_r=j_r=0$. All expressions extend to $x=0$ after the substitutions of §16.
