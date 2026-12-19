## 6. A block column at each anchor

Define
$$
 a_{-1}=b_0/\lambda,\qquad
 a_l=(b_l+(1-(l+1)u)b_{l+1})/\lambda\quad (0\le l<r).
$$
Set $a_r=b_r/\lambda$ if $r<m$, and $a_r=0$ otherwise. Define $b_{r+1}=a_r$. This last coefficient is outside (4). We have
$$
 b_l=a_{l-1}+u(m-l)a_l\qquad (0\le l\le r)
$$
by (4). When $r<m$, $1-(r+1)u=0$; when $r=m$ the factor $m-r$ vanishes. These two cases account for the endpoint conventions.

For a particular outcome string concatenate the isometries into $T=[V_0,\ldots,V_m]$ using the anchor as first setting. Then $G=T^*T$ is positive and has the same nonzero eigenvalues as the selected sum $TT^*$. Define a block column $F$ of width $q$ by
$$
 F_0=a_{-1}I_q,\quad
 F_i= V_i^*
 \left(\sum_{\substack{A\subseteq J\setminus\{i\}\\|A|\le r}}
       a_{|A|} B_A\right)V_0\quad(i\in J).
$$
Since $P_i=X_i+uI$, grouping by support yields
$$
 TF=\left(\sum_{\substack{A\subseteq J\\ |A|\le r+1}} b_{|A|} B_A\right)V_0. \tag{5}
$$
For the $X_i$ contributions, each nonempty word arises once by specifying its first letter. For the constant contributions at size $l$ there are $m-l$ choices of $i$ not in the support. This is why both coefficients in (5) match.
