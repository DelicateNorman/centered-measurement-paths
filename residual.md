## 8. What the residual contributes

Write $E=(G-\lambda I)F$. Its anchor block is
$$
 E_0=V_0^*\sum_{\substack{A\subseteq J\\1\le |A|\le r+1}}
                       b_{|A|} B_A V_0 .
$$
For any $A$ in this sum the squared norm of $V_0^* B_A V_0$, averaged over the anchor and the other outcomes, equals $\|\mathcal D_0(B_A)\|^2$: the pinching keeps precisely these diagonal blocks and $1/(nq)=1/d$. Consequently
$$
 \|E_0\|^2=\sum_{s=1}^{r+1} b_s^2
                  \sum_{\substack{A\subseteq J\\|A|=s}}\|T_0(A)\|^2. \tag{8}
$$

For $i\in J$, separate supports in (5) according as they contain $i$ or not. Using (1), the part on the remaining $s$-element set $A$ is, for $s<r$,
$$
 V_i^*\left[(b_s+(1-(s+1)u)b_{s+1}-\lambda a_s)B_A
                      +b_{s+1}\rho_i(A)\right]V_0 .
$$
The first coefficient vanishes, and all the terms indexed by distinct $A$ are orthogonal after fixing outcomes at $i$ and 0. Any remaining terms of degree $r$ or higher outside those two labels have different supports. Discard them, and average over $V_i,V_0$ as in §7. We get
$$
 \sum_{i\in J}\|E_i\|^2\ge u\sum_{s=1}^{r-1} b_{s+1}^2\Gamma_s . \tag{9}
$$
For clarity, when $r<m$ the terms dropped at sizes $r,r+1$ inside the two isometries are $b_{r+1}\rho_i(A)$ and $b_{r+1}B_A$ respectively, whenever those sizes exist.
