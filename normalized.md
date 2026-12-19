## 16. The two parameterizations

These are the explicit substitutions used in the certificate. Write $y=x^2$. The first column fixes $k$, the second fixes $n$. Each row is an expression from §15, interpreted as a product before taking limits.
$$
\begin{array}{c|c|c}
 &m=r,\ N=R& N=r,\ m=R\\ \hline
 u & y/(1+y)&1/(r+1)\\
 n/L&1+y&(r+1)x\\
 (\sqrt R D_l+n-l)/L &xD_l+1-(l-1)y&D_l+(r+1-l)x\\
 (m-l)(n-l)/R &(r-l)(1-(l-1)y)&(1-ly)(r+1-l)\\
 n/R&1+y&(r+1)y\\
 (m-l)n/R &(r-l)(1+y)&(r+1)(1-ly)\\
 R/((m-l+1)L)&1/(r-l+1)&x/(1-(l-1)y)
\end{array}
$$
For $P_s$ use the smaller of $s(1-u)$ and the following quantity, with $D=1+(r-1)y+x\theta$:
$$
 \begin{cases}
 \displaystyle
 \frac{(1+(s-1)y+x\theta)(1+sy+x\theta)}{(1+y)D},
       &m=r,\\[6pt]
 \displaystyle
 \frac{(\theta+(r+s-1)x)(\theta+(r+s)x)}{(r+1)D},
       &N=r .
 \end{cases}
$$
These are obtained directly from (12). If $k$ or $n$ equals 2, $r=1$ and no test is necessary. Otherwise the cover consists of:

* $m=r=2,\ldots,40$ with all $N\ge r$;
* $N=r=2,3,4$ with all $m\ge r$;
* $6\le n<k\le41$, a finite triangle of 630 pairs.

Indeed the first two cases each need $0<x\le1/\sqrt r$. Values beyond the last integer and the limiting endpoint can be included in the test.
