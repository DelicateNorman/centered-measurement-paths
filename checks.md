## 18. Checks and interpretation

The proof uses the scalar inequalities in §17 and the preceding analytic argument, not numerical PVM optimization. To test the derivation we separately generated six systems of independent complex orthonormal frames, with $(k,n,q)$ given by
$$
 (4,3,2),\ (5,4,1),\ (5,3,2),\ (4,5,1),\
 (5,2,2),\ (6,3,1).
$$
We evaluated the symmetrized products by explicitly enumerating permutations. Over 2,734 strings we compared the two recursions, the Rayleigh form (6), the two parts of the residual including the higher support terms discarded from (9), the multiplicities in §9 and the support propagation bound at the actual maximum. The resulting Rayleigh discrepancies were below $2\cdot10^{-15}$ on our run. These floating tests include both orders of the setting and outcome counts. They do not imply the universal result.

The rational checker rejects seven modifications including a missing ray, a gap, an insufficient endpoint, wrong eigenvalue bounds, an inadmissible domain and an overlarge cell. At $(k,n)=(42,350)$ it also rejects a tight cell at the strict-pivot test, despite valid endpoint eigenvalue checks. This does not disprove the selected-sum inequality there.

For $k\ge42,n\ge6$ the scalar condition may still work for particular pairs. A proof of the unrestricted inequality, or any counterexample, remains of interest. Candidates can be tested with the original proposal's exact strict-separator procedure [2]. No new classification of existence of higher unbiased measurements is assumed here.
