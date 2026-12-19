# Selected sums via centered products, 19 December 2026 UTC

10:28. Follow-up to #3554. Replace a scalar lower bound polynomial by a block-column Rayleigh test on the concatenated isometries. With m settings other than the anchor, let B_L be the sum over permutations of centered projections in L, W_l=sum E tr(B_L^2). A coefficient a_l at the l-subsets gives numerator weights (a_{l-1}+u(m-l)a_l)^2 and denominator weights u(m-l)a_l^2, with a_{-1} at the anchor. This sidesteps the negative cubic multiplier of the previous proof. Study W_l via the map E_i X_i A X_i=u pinch_i(A)-u^2 A.

10:29. The exact W_l recurrence has defect u times R_l=sum tr[B_A rho_i(A)] over |A|=l-1, i outside A, where rho_i(A)=sum_{nonempty D inside A} pinch_i(B_D) B_(A-D). Integrating one or two final labels rewrites R_4 as a diagonal third-order norm plus a positive multiple of R_3 and cross products of rho on pairs. Cauchy bounds suffice if the Jacobi Rayleigh form retains the lower-order defects with their correct weights.

10:30. The combined defect recursion is R_(l+1)=L_l+(m-l)u(1-lu)R_l+u C_(l-1), where C sums real traces of products of two rho's for distinct omitted labels. It comes from rho_i(A)=pinch_i(B_A)+sum_{j in A} rho_i(A-j) X_j. For k>n the last Jacobi boundary term W_n is nonnegative; it can be retained or discarded. Testing whether elementary norm bounds already close the five-setting problem.

10:31. The first numerical test covers k=5,6 for all tested n, and even n=4 at k up to 50000. The crude Cauchy inequality begins to fail at k=7 for very large n. The coefficients are the positive top eigenvector of a tridiagonal matrix with diagonal 1+(m-2j)/n and off diagonal sqrt((m-j)(n-j-1))/n. Its largest eigenvalue is the desired Laguerre root.

10:31. The sum over omitted labels in C_s can be split into Hermitian and skew-Hermitian parts. For r=m-s omissions, its Hermitian part loses at most one diagonal norm; only the skew part pays r-1. The leading pinch_i(B_A) is Hermitian. This should help beyond the crude triangle estimate.

10:32. The scalar weights simplify by putting r=min(k-1,n-1), M=max(k-1,n-1), x=1/sqrt(M); the normalized tridiagonal matrix has diagonal -2 j x and off-diagonal squared (r-j)(1-j x^2). Backward pivots give ratios of the positive recurrence coefficients. This compactifies both parameter limits. First grid with the split Hermitian bound suggests k<=8 or n<=5 uniformly.

10:33. A stronger inequality uses the upper-bound assumption itself. If G=T*T <= lambda, then ||(lambda-G)t||^2 <= lambda <t,(lambda-G)t>. Each residual block away from the anchor equals a sum of V_j* rho_j(A) times the next b coefficient (up to the last degree). Averaging yields a positive term b_l^2 Gamma_(l-1)/lambda at every level. No estimates of the spectrum below the diagonal are required for this step.

10:34. Combine residual gain b_(s+1)^2/lambda with cross-term loss. The skew part of rho at size s comes only from a sum of s products of a previous rho with a fresh X. Its aggregate squared norm is at most s(m-s)u(1-u) Gamma_(s-1). This allows propagation of only the negative coefficient to the preceding level. Numerical reach now much larger, likely above k=20 for all n.

10:35. Use r=min(m,n-1), M=max(m,n-1), x=M^(-1/2). For the positive top eigenvector ratio set D_l=n b_(l-1)/(sqrt(M)b_l). Let B_l=b_l^2/lambda and normalize the accumulated weights h_l by H_l=n h_l/(L B_l) for L=M if m=r, L=sqrt(M) otherwise. The loss ratios h_(l+1)/(n h_l) and (m-l)h_(l+1)/(n h_l) then have finite formulas at x=0. Keep the uniform lambda denominator, not the secondary numerical improvement based on k(lambda-1).

10:36. First Arb cover of k<=n up to 24, and n<=k up to n=5, passes. Also checked the finite triangular gap n<k<=24, n>=6 by endpoints. Need keep this portion explicit; a ray with k fixed and n increasing does not include smaller n. Looking at further refinements before fixing the range.

10:36. Keeping the anchor block of the squared residual adds a direct positive term. Its squared norm at anchor 0 is the sum of b_s^2 ||pinch_0(B_A)||^2 over supports A of size s. Summing over all choices of the omitted anchor, each existing L_s has multiplicity m-s. This gives the bonus b_s^2/[lambda u (m-s)] in each L_s coefficient. Testing this improvement and a separate bound on the skew part of the total omitted-label sum.

10:37. Direct dense test in independent random complex bases: corrected an axis transposition in the diagnostic. The binary boundary r=1 has an empty retained anchor sum, so the control requiring a strictly positive retained part was corrected there. Five systems, 2005 total strings, maximum Rayleigh discrepancy 1.66e-15; matrix recurrences and lower bounds on the two residual contributions pass.

10:38. Better propagation: use the assumed cap on the full selected sum to bound multiplication from support size s-1 to s. The degree-s diagonal contribution controls the reverse contraction by conditional Cauchy, divided by (m-s)u. The resulting loss factor is bounded by (m-s)u (lambda-(k-s+1)u)(lambda-(k-s)u)/(lambda-2u). The independent sample grid now points toward all k up to about 40.

10:40. All 35 finite pairs 6<=n<41 at k=41 pass as well. The present sufficient condition stops near (42,246). Do not infer a counterexample. Equality should imply all pinches of centered symmetrized words through support r vanish: the carried Hermitian square completion is strict in its pivot and can be read bottom-up; the discarded last anchor square covers the top order r. For k>n, the remaining resolvent interpolations require only powers <=n-1.

10:41. The dyadic cover with 3% reserved slack contains 2023 adjoining intervals on 42 infinite rays plus 630 individual integer pairs. To check independently, use exact integer trailing determinants both for positive definiteness at endpoints and for the monotone lower and upper Schur pivots at opposite corners. Scalar chains will use rational bounds with outward rounding; no use of the Arb routines.

10:43. Expanded the matrix test to check the residual *identity* including all omitted high degrees, exact accounting of the terminal anchor gain, and the propagation estimate at the actual selected-sum maximum. Six systems now total 2734 strings. Seven mutated covers failed, as did a cell outside the claimed range at (42,350). The independent rational checker certifies the full 41/5 range, upper pivot ratio at most .969929.

10:47. Final scope check: include k=2 or n=2 via r=1 (only the terminal anchor term); if k>n the interpolation argument needs only powers through n-1. The two occurrences of n-l and n-l-1 in the normalized weight recursion come from different recursions. The spectral comparison matrix after reversal has diagonal 2j+1+|k-n|. The statement does not decide existence of k-fold unbiased families.
