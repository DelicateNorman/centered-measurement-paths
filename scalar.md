## 12. A scalar sufficient condition

For $2\le l\le r$ put
$$
 d_l=\frac{u h_{l+1}}{h_l},\qquad
 j_l=(m-l)d_l,\qquad t_l=B_l'/h_l .
$$
In particular $d_r=j_r=0$. Start with $c_r=0$. Descend from $l=r$ through 2 by the following test:
$$
 \beta_l=d_l+c_l-t_l<\chi_l . \tag{13}
$$
After each successful test with $l>2$ set
$$
 \begin{aligned}
 f_l&=\max\left(0,\ j_l+c_l-t_l,\
                    \frac{\beta_l}{1-\beta_l/\chi_l}\right),\\
 c_{l-1}&=P_{l-1} j_{l-1} f_l .
 \end{aligned} \tag{14}
$$
For $r=1$ these tests are empty. The quantities are scalar functions of $k,n$. The bound $M\le\lambda$ entered only in deriving necessary inequalities; it is not a numerical input to the test.

To prove sufficiency, take $s=l-1$ in (10) after a possible loss $c_l h_l\Gamma_s$ from the next higher support size. Divide this summand by $h_l$. By (11) it is at least
$$
 \chi_l L_s-\beta_l\Gamma_s^H-(j_l+c_l-t_l)\Gamma_s^K .
$$
Recall $\rho_i(A)=T_i(A)+U_i(A)$. For Hermitian parts use the exact identity
$$
 \chi\|T\|^2-\beta\|T+U_H\|^2
 =(\chi-\beta)\left\|T-\frac{\beta}{\chi-\beta}U_H\right\|^2
      -\frac{\beta}{1-\beta/\chi}\|U_H\|^2.
$$
The skew part costs only a multiple of $\|U_K\|^2$. Consequently the net cost beyond the positive squares is at most $f_l J_s$ in these units.
