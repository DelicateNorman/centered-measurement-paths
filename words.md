## 2. Random outcomes and supports

Take a direct sum of copies of the original tuple, one for each independent cyclic relabelling of the $n$ outcomes at all $k$ settings. Every outcome in the enlarged space has the same positive rank $q$ and each selected sum contains all original selected sums as blocks. This preserves $M$. The algebraic identities below pass to the original block and from the original to every relabelling. This reduction includes zero projections.

Hence the dimension is $d=nq$. Use $u=1/n$ and $m=k-1$. Independently choose one uniform outcome at each setting, writing $P_i$ for the corresponding projection and $V_i$ for a fixed isometry onto its image depending only on that outcome. Write
$$
 X_i=P_i-uI,\qquad \mathbb E X_i=0,\qquad
 \mathbb E X_i^2=u(1-u)I .
$$
Use the real inner product $\langle F,G\rangle=\mathbb E\Re\operatorname{Tr}(F^*G)/d$ for random square matrices on this space. For rectangular matrices with $q$ columns the normalization is by $q$ instead of $d$.

For any set $A$ let
$$
 B_A=\sum_{\sigma}X_{\sigma(1)}\cdots X_{\sigma(|A|)},\qquad B_\varnothing=I ,
$$
where $\sigma$ runs over all orderings of $A$. This is Hermitian by reversal. A matrix function has support $A$ in the following sense: it depends only on outcomes in $A$ and has conditional mean zero in each of them. Functions on different such supports are orthogonal by averaging a variable in their symmetric difference. The $B_A$ have this property. Multiplying functions on disjoint supports gives the union as a support.

We distinguish an anchor setting, denoted by $0$, and call the set of all other settings $J$, of size $m$. Every expectation still includes the anchor, although most functions will be independent of it. Later we sum over the possible choices of anchor.
