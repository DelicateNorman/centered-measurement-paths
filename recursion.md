## 4. Recursion of the errors

For the fixed anchor define sums over all $A\subseteq J$ of size $s$ and $i\in J\setminus A$:
$$
 L_s=\sum_{A,i}\|T_i(A)\|^2,\qquad
 \Gamma_s=\sum_{A,i}\|\rho_i(A)\|^2 ,
$$
$$
 C_s=\sum_A\sum_{i\ne j\in J\setminus A}
               \langle \rho_i(A)^*,\rho_j(A)\rangle .
$$
The last sum is over **ordered** pairs. The trace it takes is the real trace of the product with no adjoint on either factor. In particular $C_0=0$, $R_1=0$.

For $s\ge1$ put $U_i(A)=\rho_i(A)-T_i(A)$. Expanding the last letter of the nonempty complementary support gives
$$
 U_i(A)=\sum_{j\in A}\rho_i(A-j) X_j,
 \qquad A-j=A\setminus\{j\}.
$$
Consequently
$$
 R_{s+1}= L_s+(m-s)u(1-su)R_s+u C_{s-1}. \tag{3}
$$
To verify this, $\langle B_A,T_i(A)\rangle=\|T_i(A)\|^2$ by pinching. For the rest cyclically move $X_j$ to the front of the trace of $B_A\rho_i(A-j) X_j$. Average it together with $B_A$ by (1) at support size $s-1$. The term containing $B_{A-j}$ has $m-s$ choices of $j$ for each fixed $(A-j,i)$; the other term sums exactly to $u C_{s-1}$.

The mixed products in $C_s$ are not assumed positive. Keeping the residual of the Gram test, in addition to its mean quadratic form, is useful for controlling these products.
