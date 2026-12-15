# 950　同组支撑同次数的 Hermite 项一起估计

2026-12-15。解析证明草稿，待独立复核。下文使用 [949](949-equal-block-cost.md) 的等权三元组和 [945](../942-948/945-block-comparison.md) 的谱扰动。潜变量 $Y$ 在参考模型中有 $3N$ 个独立标准正态坐标，扰动后协方差为 $I+A$，矩阵 $A$ 组内各块为零。写 $\epsilon=\|A\|_{\rm op}\le10^{-4}$。

## 1　一个多项式矩不等式

若 $V$ 是归一化多元 Hermite 多项式中总次数恰为 $j$ 的项的线性组合，则
$$
                          \|V\|_{16}\le16^{j/2}\|V\|_2. \tag{1}
$$
给出只用配对的证明。对有序的坐标列表 $(i_1,\ldots,i_j)$，记 $:Y_{i_1}\cdots Y_{i_j}:$ 为各坐标按出现次数使用未归一化概率型 Hermite 多项式后的乘积。存在对称实张量 $T$ 使
$$
                  V=\sum_{i_1,\ldots,i_j} T_{i_1\ldots i_j}
                                      :Y_{i_1}\cdots Y_{i_j}: .
$$
每个多指标按相应列表的排列数等分系数即可。将 $p$ 个生成函数相乘取期望，得到
$$
 \mathbb E\prod_{a=1}^p
       \exp(x_a^{\mathsf T}Y-\|x_a\|^2/2)
         =\exp\left(\sum_{a<b}x_a^{\mathsf T}x_b\right).
$$
因此 $p$ 个这样的乘积项取期望时，按不同列表之间的完全配对求和，配对位置的坐标必须相同。由 $p=2$ 和张量对称性，$\mathbb E V^2=j!\|T\|_F^2$。

对 $p=16$，任意一套配对给出的收缩绝对值至多 $\|T\|_F^{16}$。确实，先将 16 份张量逐项取绝对值。每个配对产生一个独立求和下标，只出现于两个不同的张量因子中。依次对每个这样的下标用 Cauchy–Schwarz，两个相关因子各换成对这一下标的平方和开方，仍各自只依赖其余原有下标。全部下标处理完毕即得所述乘积。

放宽为全部配对，数量至多
$$
 (16j-1)!!\le\sqrt{(16j)!}\le16^{8j}(j!)^8 .
$$
第一步是奇数乘积不超过偶数乘积，第二步用多项式系数 $(16j)!/(j!)^{16}\le16^{16j}$。取 16 次方根即得 (1)，常数项也直接成立。

## 2　固定涉及的组

用 [944](../942-948/944-block-coefficients.md) 的系数和组支撑。令 $\mathcal S$ 为指定的 $k$ 个组。把 $\mathcal S(d)=\mathcal S$、总次数为 $2n$、每组总次数均为偶数的多指标合在一起，写
$$
 V_{\mathcal S,n}(A)=\sum_d c_d(A)h_d(Y),\qquad
 b_{\mathcal S,n}(A)=\left(\sum_d|c_d(A)|^2\right)^{1/2}.
$$
每个这样的多项式对 $\mathcal S$ 中任一个完整组先积分都为零，故
$\mathbb E[I V_{\mathcal S,n}]=\mathbb E[\Delta I\,V_{\mathcal S,n}]$。注意这里仅把拒绝指示里相应组的 p 值改成 1，多项式始终保留原来的潜变量。

由正交性 $\|V_{\mathcal S,n}\|_2=b_{\mathcal S,n}(A)$。把 (1) 代入 949 式 (3)，再用 [945 式 (2)](../942-948/945-block-comparison.md) 的绝对收敛展开，得到
$$
 |F-F_0|\le\sum_{k=2}^N
 \underbrace{2^{k-2}(6.3\,k\alpha/N)^{15k/16}}_{J_k}
        \sum_{n\ge k}16^n\sum_{|\mathcal S|=k} b_{\mathcal S,n}(A). \tag{2}
$$
[951](951-low-support.md) 处理 $k=2$ 及 $k=n=3$ 的部分。[952](952-high-support.md) 控制其余部分。
