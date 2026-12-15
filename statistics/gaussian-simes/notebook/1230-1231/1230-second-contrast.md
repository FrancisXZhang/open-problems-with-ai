# 1230　两个差方向之间还可加入相关

2026-12-15。证明草稿，使用 [1226 的区间核验](../1224-1229/1226-shared-certificate.md)，待独立复核。[额外的有理数核验](../checks/check_second_contrast.py) · [输出](../results/second-contrast.txt)。

## 1　结论

沿用 [1224](../1224-1229/1224-shared-direction.md) 的记号。将原来独立的两个差方向 $T,T'$ 改为相关 $\lambda$ 的标准高斯对，仍与 $(S,S')$ 独立。假设
$$
             |r|,|s|\le3/4,\qquad |c|\le1,\qquad |\lambda|\le9/500 .
$$
此时两对内部相关为 $-r,-s$，交叉矩阵为
$$
 \begin{pmatrix}d+f&d-f\\d-f&d+f\end{pmatrix},
 \quad d=\frac{c\sqrt{(1-r)(1-s)}}2,\quad
 f=\frac{\lambda\sqrt{(1+r)(1+s)}}2 .
$$
则四个等权双侧高斯检验在所有水平下满足 Simes 不等式，恰在独立时等号成立。允许任意原始调号和重排。

例如取 $r=s=1/3,c=-1,\lambda=9/500$，交叉相关为 $-1/3\pm0.012$。四变量和仍为零。六条相关边的绝对值现在有三档，每档出现在一对不相交的边上。任意重排后四条交叉边都含两档绝对值，至少相差 $0.012$。因此不在 [1228 式 (1)](../1224-1229/1228-shared-levels.md) 的邻域内。

## 2　第二个方向的两条误差界

记接受概率为 $A_\lambda$，$\delta=1-\alpha$，$\mathcal A$ 为接受事件。结论所需的两个界为
$$
 \begin{aligned}
 |A_\lambda-A_0|&\le
 \sqrt{A_0(1-A_0)}\,\frac{\lambda^2}{\sqrt{1-\lambda^4}},\\
 A_0-A_\lambda&\le \frac{4\delta\lambda^2}{1-\lambda^2}.                 \tag{1}
 \end{aligned}
$$

**第一式。** 单独把 $T$ 或 $T'$ 反号只会交换一对原变量。相对于 $\lambda=0$ 的测度，相关正态密度比可以对两个符号平均。在该测度下，密度比的 Hermite 展开由 $\mathbb E_\lambda h_i(T)h_j(T')=1_{i=j}\lambda^i$ 给出。密度比平方可积，因为 $|\lambda|<1$，二元协方差的两个特征值都小于 2。符号平均后去掉常数项，得到正交级数
$$
 \sum_{h\ge1}\lambda^{2h}h_{2h}(T)h_{2h}(T').
$$
其平方范数为 $\lambda^4/(1-\lambda^4)$。与 $1_{\mathcal A}-A_0$ 用 Cauchy–Schwarz 即得第一式。完整矩阵奇异时仍可在 $(T,T')$ 和 $(S,S')$ 的乘积测度下计算。

**第二式。** 平均后的密度比为
$$
 (1-\lambda^2)^{-1/2}
 \exp\!\left(-\frac{\lambda^2(T^2+T'^2)}{2(1-\lambda^2)}\right)
 \cosh\!\left(\frac{\lambda TT'}{1-\lambda^2}\right)
 \ \ge\ 1-\frac{\lambda^2(T^2+T'^2)}{2(1-\lambda^2)} .
$$
接受时至少一个 $|Z_i|<z_\alpha=\Phi^{-1}(1-\alpha/2)$。在基准测度下，给定每个这样的中心区间，$T$ 的二阶矩都至多为 1。由一维回归，该矩为 $1-\rho^2+\rho^2\mathbb E[Z_i^2\mid |Z_i|<z_\alpha]\le1$，其中 $\rho$ 是 $T$ 与 $Z_i$ 的相关。$T'$ 同理。故 $\mathbb E_0[(T^2+T'^2)1_{\mathcal A}]\le8\delta$，即得第二式。

## 3　与已有余量对接

两端用 [1060](../1046-1062/1060-four-low.md) 和 [580](../577-582/580-four-high.md)，没有两项的相关绝对值等于 1。中段取 $q=17/20$。在单位和、差方向下，相关阵偏离单位阵的部分按两个方向分块。和方向的块与 1224 相同。差方向的块为
$$
 \begin{pmatrix}r&2f\\2f&s\end{pmatrix},
$$
算子范数至多 $3/4+(7/4)(9/500)<q$。若和方向的块也在谱范围内，用 [1222](../1217-1223/1222-dense-levels.md)。否则 $c^2>T_q(r,s)$，基准模型 $\lambda=0$ 直接有 1226 的全部余量。

逐行取[原始输出](../results/shared-pairs.txt)中 34 个水平段的下界，行内上端点记为 $b$，相应的向下取整值还原为 $\mu$。于是 $A_0-\delta\ge\mu\delta$。若 $b\le1/2$，由 $A_0\ge\delta\ge1-b$ 得 $A_0(1-A_0)\le b(1-b)$，其余情形用 $1/4$。当 $b\le0.76$，用 (1) 第一式的损失上界除以 $1-b$。余下各行用第二式除以 $\delta$。程序用有理数及整数平方根验证每行从 $\mu$ 扣除该损失后至少余 $331\cdot10^{-8}$。这证明严格性。独立时仍用独立等式。

这个方法只在额外方向具有单独反号对称性时消去线性项。任意旋转组间相关的两个主方向，一般会破坏这种对称性。
