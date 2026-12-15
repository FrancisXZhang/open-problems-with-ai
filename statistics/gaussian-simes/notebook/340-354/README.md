**English**　|　[中文](README.zh-CN.md)

# 340–354 · An average over pairs

[Average](349-average-criterion.md) · [Small mean square](354-small-mean.md) · [Checks](../../REPRODUCE.md)

**Partial draft awaiting independent review**

Fix $0<a<1$. Write $T=\log m$, put $r_{ii}=0$ and set $r_{ij}=|\rho_{ij}|$ for $i\ne j$. The draft gives a sufficient condition using one average.

$$
 \frac{1}{m^2}\sum_{i,j} \exp(C_a T\log T\, r_{ij})\le 2.
$$

For sufficiently large $m$ this gives the following bound for every $0<\alpha\le a$ under the global null.

$$
 \Pr(\exists k:\ p_{(k)}\le k\alpha/m)
 \le \alpha-d_a(\alpha/m)^2\log(m/\alpha)\sum_{i<j}\rho_{ij}^2 .
$$

The constants $C_a,d_a>0$ and the starting dimension are unknown. For example, taking $a=0.05$ targets all levels up to 5%. The result does not certify a given finite study. The 5% decision rule stays the same when the range expands.

[Note 354](354-small-mean.md) allows a few correlations of fixed size. For any fixed $q>0$ an alternative sufficient condition is

$$
 \frac{T^2}{m^2}\sum_{i,j} r_{ij}^2\le T^{-q},\qquad
 \frac1{m^2}\sum_{i,j}\exp(C_{a,q}T r_{ij})\le 2 .
$$

<details>
<summary>Why prove a range of levels?</summary>

A guarantee at 5% alone gives no 1% guarantee by monotonicity. Here is an example **outside the Gaussian model**. Let $p_1$ be uniform on $(0,1]$. Divide the interval into 200 equal bins. Form $p_2$ by swapping bins 1 and 3, preserving the position within each bin and leaving all other bins fixed. Both p values are uniform.

For two tests the rule rejects when the smaller p value is at most $\alpha/2$ or both are at most $\alpha$. At 5% exactly the first ten bins of $p_1$ lead to rejection. At 1% bins 1 and 3 pass the first threshold and bin 2 passes the second. The rejection probabilities are 5% and 1.5%, respectively.

</details>

| Notes | Argument |
| --- | --- |
| [340](340-flat-density.md) → [341](341-support-variation.md) | A constant density cancels |
| [342](342-random-pairing.md) → [343](343-average-cutoff.md) → [344](344-weak-logarithms.md) | Random pairings and the leading term for weak correlations |
| [345](345-large-ranks.md) → [346](346-four-labels.md) → [347](347-pair-tail.md) | Small mean square and the contribution of each pair |
| [348](348-moment-bound.md) → [349](349-average-criterion.md) | The other range, combined bound and two singular examples |
| [350](350-averaged-rows.md) → [351](351-capped-boundary.md) → [352](352-boundary-error.md) | Row averages and a cap on the ranks |
| [353](353-many-edges.md) → [354](354-small-mean.md) | Disjoint edges and an example with two independent blocks |
