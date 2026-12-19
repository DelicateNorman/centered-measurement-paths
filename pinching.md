## 3. Pinching and a first recursion

For $i\notin A$ use the deterministic pinching map
$$
 \mathcal D_i(Y)=\sum_a P_{a|i} Y P_{a|i}.
$$
It is an orthogonal projection in the trace inner product. Define
$$
 T_i(A)=\mathcal D_i(B_A),\qquad
 \rho_i(A)=\sum_{\varnothing\ne D\subseteq A} T_i(D)B_{A\setminus D}.
$$
Both have support $A$; $\rho_i(\varnothing)=0$. The first is Hermitian, but the second need not be. Use the first identity below to separate a fresh setting and the second to identify the residual:
$$
\begin{aligned}
 \mathbb E_i X_i B_{A+i}
   &=u(1-(s+1)u)B_A+u\rho_i(A),\\
 V_i^* B_{A+i}
   &= V_i^*\big[(1-(s+1)u)B_A+\rho_i(A)\big],
\end{aligned} \tag{1}
$$
where $s=|A|$, $A+i=A\cup\{i\}$ and $\mathbb E_i$ averages only the outcome at $i$. Indeed expand $B_{A+i}=\sum_{D\subseteq A} B_D X_i B_{A\setminus D}$. For each $D$ use
$$
 \mathbb E_i X_i B_D X_i=u\,\mathcal D_i(B_D)-u^2 B_D ,
 \qquad V_i^* B_D P_i=V_i^*\mathcal D_i(B_D).
$$
For each fixed size of $D$ the sum of $B_D B_{A\setminus D}$ is $B_A$ since every ordering is cut once.

Define $W_l=\sum_{A\subseteq J,|A|=l}\|B_A\|^2$, $W_0=1$, and
$$
 R_l=\sum_{\substack{A\subseteq J,\ |A|=l-1\\i\in J\setminus A}}\langle B_A,\rho_i(A)\rangle .
$$
Expanding by the last letter in one copy of each $B_{A+i}$ and using (1) in the other gives
$$
 W_l=(m-l+1)u(1-lu)W_{l-1}+uR_l . \tag{2}
$$
