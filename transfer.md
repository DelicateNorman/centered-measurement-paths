## 13. End of the descent

For $s=l-1\ge2$, the loss $h_l f_l J_s$ is at most
$$
 h_l f_l (m-s)u P_s\Gamma_{s-1}
             =h_{l-1} c_{l-1}\Gamma_{s-1}
$$
by (12) and (14). At $s=1$, $U_i(A)=0$ so there is no further cost. Thus (10) implies
$$
 0\ge \frac{B_r'}{u}A_r
   +\sum_{l=2}^r h_l(\chi_l-\beta_l)
      \sum_{\mathrm{anchors},A,i}
      \left\|T_i(A)-\frac{\beta_l}{\chi_l-\beta_l}U_i(A)_H\right\|^2 ,
$$
where $|A|=l-1$ in the inner sum and the indices omit the anchor as before. Every displayed weight is positive when (13) succeeds. At size 1 all pinches therefore vanish. If they vanish through size $s-1$, the expansion in §4 gives $U_i(A)=0$ at size $s$, since every contributing $\rho_i(A-j)$ is zero. Induction gives $L_s=0$ for $1\le s<r$. Because $m-s>0$ there, $A_s=0$ as well. The first term imposes $A_r=0$, including when $r=1$.

These conclusions hold for every outcome choice, not just on average: there are finitely many choices, each with positive sampling probability. In particular for every anchor projection $P$ and every disjoint nonempty set $A$ of size at most $r$,
$$
 P B_A P=0 . \tag{15}
$$
This deduction uses no existence hypothesis for a system attaining the spectral cap.
