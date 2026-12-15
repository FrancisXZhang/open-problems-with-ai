**English**　|　[中文](README.zh-CN.md)

# 545–547 · Three equiangular lines

[Proof](proof.md) · [Proof notes](545-equiangular.md) · [Error bound](546-reference-error.md) · [5%](547-three-clusters.md) · [Checks](../../REPRODUCE.md)

**Special case, pending independent review**

Project a standard Gaussian vector onto three lines in one plane at angles $0,\pi/3,2\pi/3$. For any positive weights $w_i$ summing to one and every $0<\alpha<1$, the draft gives the following bound on the probability of a two-sided Simes rejection, with $a=\Phi^{-1}(1-\alpha/2)$.

$$
 F\le\alpha-\sqrt3\,\alpha^2(1-e^{-4a^2/3})w_1w_2w_3 .
$$

The proof uses the fact that the largest absolute projection equals the sum of the other two. The sum of three directional second derivatives in the mass triangle drives the maximum to its boundary. Arbitrarily many copies of each line are allowed.

**At 5%**　With three equal group weights, the probability is below 0.0499 even if every unit direction departs from its reference by Euclidean distance up to 0.0045 after a possible sign change. The dimension and group sizes are unrestricted. The same numerical distance is not asserted at other levels.
