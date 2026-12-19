## 10. Sign of the cross products

Write a matrix $Y=Y_H+Y_K$ as the sum of its Hermitian and skew-Hermitian parts. These are orthogonal for the real trace inner product. Write $\Gamma_s=\Gamma_s^H+\Gamma_s^K$ for the corresponding sums of squared norms of $\rho_i(A)$, including all anchors as in §9.

For a fixed anchor and support there are $m-s$ possible omitted labels $i$. Summing first over $i$ at this fixed support, the Hermitian part of $C_s$ contributes
$$
 \left\|\sum_i \rho_i(A)_H\right\|^2
                -\sum_i\|\rho_i(A)_H\|^2 .
$$
The skew-Hermitian part contributes the **negative** of the analogous expression because the first argument in $C_s$ is adjointed. Bound the square of the skew sum above by $m-s$ times its diagonal sum. Adding over supports and anchors gives
$$
 C_s\ge-\Gamma_s^H-(m-s-1)\Gamma_s^K . \tag{11}
$$

The leading term $T_i(A)$ is Hermitian. Thus the skew term in $\rho_i(A)$ comes entirely from $U_i(A)$ of §4. Denote the sum of the squared norms of these $U_i(A)$, over all anchors, supports of size $s$ and omitted labels, by $J_s$. In particular $J_1=0$. The direct Cauchy estimate is
$$
 J_s\le s(m-s)u(1-u)\Gamma_{s-1} .
$$
Indeed use $s$ times the sum of the squares in the last-letter expansion of $U_i(A)$. Averaging the fresh $X_j^2$ gives $u(1-u)$, and each preceding support admits $m-s$ choices of $j$. A second estimate uses the selected-sum cap and is stronger in part of the parameter domain.
