## 11. A bound between consecutive support sizes

Fix an anchor and an omitted label $i$. On the other $m-1$ settings, $S=\sum_{j}P_j\le(\lambda-2u)I$ by averaging the two excluded settings. For $2\le s\le r-1$ let $F$ sum the functions $F_D=\rho_i(D)$ on size $s-1$ supports, and $Y$ sum $Y_A=U_i(A)$ on size $s$. Use right multiplication by $S$ on the real Hilbert space of matrix functions.

Distinct supports of the same size differ in at least two variables. Inserting one $P_j$ therefore leaves such cross terms zero. A support of size $b$ has $m-1-b$ choices of unused setting, each contributing $u$ times its squared norm to the diagonal form of $S$. The other diagonal terms are nonnegative. Moreover the size-$s$ component of $F S$ is exactly $Y$, since only a fresh label can increase the size. Consequently
$$
 \langle F S,Y\rangle=\|Y\|^2,\qquad
 \langle Y S,Y\rangle=(m-1-s)u\|Y\|^2+D,
$$
where $D=\sum_{A,j\in A}\|Y_A P_j\|^2$. In the cross term use
$$
 \|Y\|^2=\sum_{A,j\in A}\langle F_{A-j}P_j,Y_A P_j\rangle ,
 \qquad \|Y\|^4\le(m-s)u\|F\|^2 D .
$$
Cauchy for the positive form $(\lambda-2u)I-S$ gives
$$
 \|Y\|^4\le a\|F\|^2(b\|Y\|^2-D),
 \quad a=\lambda-(k-s+1)u,\quad b=\lambda-(k-s)u .
$$
Combining the two and using $a+(m-s)u=\lambda-2u$ proves, including the zero case,
$$
 J_s\le(m-s)u\,P_s\Gamma_{s-1},\qquad
 P_s=\min\{s(1-u),ab/(\lambda-2u)\}. \tag{12}
$$
We used $\lambda\ge ku$ from the mean eigenvalue under the cap.
