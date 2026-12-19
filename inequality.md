## 9. The combined necessary inequality

Sum (7) over all choices of anchor. Hereafter $L_s,\Gamma_s,C_s,R_s$ denote their sums over anchors. Put
$$
 B_l' = b_l^2/\lambda,\qquad
 h_r=a_{r-1}b_r,\quad
 h_l=a_{l-1}b_l+(m-l)u(1-lu)h_{l+1}
       \quad (2\le l<r).
$$
The prime is a label. Put $h_{r+1}=0$; ignore $h_r$ if $r=1$. Inserting (3) successively gives
$$
 \sum_{l=2}^r a_{l-1}b_l R_l
   =\sum_{s=1}^{r-1}\big[h_{s+1}L_s+u h_{s+2}C_s\big].
$$

Define $A_s=\sum_{i,A}\|T_i(A)\|^2$ over all settings $i$ and all $s$-element subsets $A$ avoiding $i$, without a separate anchor. In the sum of (8) this term occurs with coefficient $b_s^2$. For $s<r$ we have $L_s=(m-s)A_s$, since the anchor must avoid $A$ and $i$. Collect (6)–(9), divide by $u$, and discard only nonnegative terms. We obtain
$$
 0\ge\frac{B_r'}{u} A_r+
 \sum_{s=1}^{r-1}
 \left[h_{s+1}\chi_{s+1}L_s+
       B_{s+1}'\Gamma_s+u h_{s+2} C_s\right], \tag{10}
$$
where
$$
 \chi_l=1+\frac{B_{l-1}'}{u(m-l+1)h_l}\quad (2\le l\le r).
$$
We retain the size-$r$ anchor term separately, even when $m=r$. No division by $m-r$ is used. The goal is to show that all $A_s$ through $r$ vanish.
