# 545–547 · Three equiangular lines / 三条等角直线

[Proof / 英文证明](proof.md) · [中文证明](545-equiangular.md) · [Error bound / 误差界](546-reference-error.md) · [5% / 数值例](547-three-clusters.md) · [Checks / 复算](../../REPRODUCE.md)

**Special case, pending independent review / 特例证明草稿，待独立复核**

Project a standard Gaussian vector onto three lines in one plane at angles $0,\pi/3,2\pi/3$. For any positive weights $w_i$ summing to one and every $0<\alpha<1$, the draft gives the following bound on the probability of a two-sided Simes rejection, with $a=\Phi^{-1}(1-\alpha/2)$.\
标准高斯向量投影到同一平面上角度为 $0,\pi/3,2\pi/3$ 的三条直线。三组正权重合计为 1，令 $a=\Phi^{-1}(1-\alpha/2)$。对任意显著性水平，草稿给出的双侧 Simes 误报率上界为

$$
 F\le\alpha-\sqrt3\,\alpha^2(1-e^{-4a^2/3})w_1w_2w_3 .
$$

The proof uses the fact that the largest absolute projection equals the sum of the other two. The sum of three directional second derivatives in the mass triangle drives the maximum to its boundary. Arbitrarily many copies of each line are allowed.\
证明利用最大绝对投影等于另两个绝对投影之和，合计质量三角形内三个方向的二阶导数，将最大值推到边界。每条直线可重复任意多次。

**At 5% / 在 5% 水平**　With three equal group weights, the probability is below 0.0499 even if every unit direction departs from its reference by Euclidean distance up to 0.0045 after a possible sign change. The dimension and group sizes are unrestricted. The same numerical distance is not asserted at other levels.\
三组等重时，组内各单位方向经调号后与参考方向的欧氏距离至多为 0.0045，即可得到误报率小于 0.0499。维度和组内项数不限。这一数值距离仅用于该水平。
