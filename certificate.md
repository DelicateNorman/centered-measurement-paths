## 17. Independent verification of (13)

The file cover.json supplies 2,023 adjacent cells on 42 rays, plus the 630 finite cases. All endpoints have denominator $2^{26}$. A cell gives lower and upper endpoints for $x$ followed by a lower and an upper bound for $\theta$. The ray flag is 1 for the first column of §16 and 0 for the second. The actual proof test uses the supplied data, independent of the procedure that found the subdivision.

The standard-library verifier checks coverage by integer comparisons and tests the lower $\theta$ bound at the right endpoint and the upper bound at the left. For the lower it checks that the determinant of the shifted matrix $\theta I-J(x)$ is nonpositive, where $J$ is the normalized matrix of §15. For the upper it checks all trailing principal minors strictly positive. These suffice by positive definiteness and monotonicity. Off-diagonal squares and diagonal entries make the scaled minor recursion integral.

Each $D_l$ is the ratio of consecutive trailing determinants of $\theta I-J(x)$ starting at $l,l+1$. With positive pivots these ratios are increasing separately in $\theta$ and $x$, by the backward recursion. The verifier checks the smaller mixed corner through index 2 and uses the larger corner for the upper bounds. This avoids dependency on numerical root finding.

For $H_l$ and the other inputs the verifier uses the individual lower and upper factors of §16. It bounds $d_l,j_l,P_s$ upwards, $\chi_l,t_l$ downwards, and propagates an upper bound on $c_l$. The term $\beta/(1-\beta/\chi)$ is increasing in $\beta$ and decreasing in $\chi$ on the relevant domain $\beta<\chi$, $\chi>0$. Rational bounds are rounded outwards to multiples of $10^{-24}$ at intermediate steps. The largest certified upper bound on $\beta_l/\chi_l$, rounded up to parts per million, is $969929/10^6<.97$.

The separate generator brackets $\theta$ by leading minors and uses 144-bit Arb balls on the recursions to choose the cells. Both computations check strict inequalities. A failure of this criterion outside the stated region is inconclusive.
