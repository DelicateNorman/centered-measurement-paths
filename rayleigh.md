## 7. Telescoping the Rayleigh form

Use (5), orthogonality across supports and independence at the anchor. The average of $V_0 V_0^*$ is $uI$ so $u/q=1/d$ converts the trace normalization. Similarly average $V_i V_i^*$ within the norm of $F_i$. This gives
$$
 \|TF\|^2=\sum_{l=0}^{r+1} b_l^2 W_l,\qquad
 \|F\|^2=a_{-1}^2+\sum_{l=0}^{r} (m-l)u\,a_l^2 W_l ,
$$
taking $W_{m+1}=0$. For $0\le l<r$,
$$
 b_l^2-\lambda(m-l)u a_l^2
 =a_{l-1}b_l-(m-l)u(1-(l+1)u)a_l b_{l+1}.
$$
At $l=r$ the subtracted term is zero and the left side still equals $a_{r-1}b_r$. Since $\lambda a_{-1}^2=a_{-1}b_0$, (2) gives
$$
 \|TF\|^2-\lambda\|F\|^2
 =u\sum_{l=2}^r a_{l-1}b_l R_l+b_{r+1}^2 W_{r+1}. \tag{6}
$$
The sum is zero if $r=1$.

Suppose now $M\le\lambda$. On each outcome string, $0\le G\le\lambda I$ gives $(G-\lambda I)^2\le\lambda(\lambda I-G)$. Thus
$$
 0\ge\|TF\|^2-\lambda\|F\|^2
           +\lambda^{-1}\|(G-\lambda I)F\|^2 . \tag{7}
$$
If $M<\lambda$, the first difference alone is strictly negative; the combined expression need not be strictly negative on the kernel of $G$. We will prove rigidity under $M\le\lambda$ and recover the bound from that rigidity.
