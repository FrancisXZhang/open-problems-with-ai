# 103　对称化以后，高斯密度的每个 Hermite 系数保留平均相关平方和

2026-12-13。独立证明草稿。用于 [106](106-uniform-all-levels.md) 的全水平谱条件。关键是把同型的单项式作为一个整体估计。以下 $C$ 总表示可变化的绝对常数。

## 1　归一化

记 $H_j$ 为概率型 Hermite 多项式，生成函数为 $\exp(xz-z^2/2)$，记 $h_j=H_j/\sqrt{j!}$。对标准正态正交归一，$h_j'=\sqrt j\,h_{j-1}$。这些式子均可对生成函数求导或求两个生成函数乘积的均值得到。

令 $R=I+A$ 是 $m$ 维相关阵，$\epsilon=\|A\|_{\rm op}\in(0,1)$，$S_2=\sum_{i<j}A_{ij}^2$。对正整数 $d$ 的一个分拆，用 $k_j\ge0$ 表示部件 $j$ 的个数，
$$
\sum_{j\ge1}j k_j=d,\qquad k=\sum k_j\le m,\qquad
N_{\boldsymbol k}=\frac{m!}{(m-k)!\prod_j k_j!}.
$$
在 $m$ 个坐标中分别放 $k_j$ 个 $h_{2j}$，其余位置放 1。对所有 $N_{\boldsymbol k}$ 个不同乘积求和，除以 $\sqrt{N_{\boldsymbol k}}$，得 $P_{\boldsymbol k}$。在独立标准正态下各 $P_{\boldsymbol k}$ 正交归一。以下只用非空分拆。
$$
\boxed{\quad |E_R P_{\boldsymbol k}|\le C^d\, \epsilon^{d-2}\,\frac{S_2}{m} .\quad}\tag{1}
$$
$k=1$ 时期望为零。$k\ge2$ 时 $d\ge2$。高次项不丢失 $S_2/m$，允许只有很少的非零相关。

## 2　提取协方差的次数

写 $D=A/\epsilon$，$R_u=I+uD,\ 0\le u\le1$。由
$$
E_{R_u} e^{z^\top Z-z^\top z/2}=\exp(u z^\top D z/2)
$$
的 $2d$ 次系数，$E_{R_u}P_{\boldsymbol k}=u^d E_{R_1}P_{\boldsymbol k}$，即使 $R_1$ 奇异也成立。以下估计 $u=1$ 的系数。所有 $R_u$ 的谱上界至多 2，故可用 [91 第 2 节](../051-100/91-count-explicit.md) 的高斯乘积界
$$
|E_{R_u}\prod_i f_i(Z_i)|\le \prod_i\|f_i\|_2 ,\tag{2}
$$
右侧为单变量标准正态范数。复多项式先逐项取模，再截断逼近，单调收敛即可。

对每个 $k_j>0$ 引入复变量 $z_j$，取 $|z_j|=\sqrt{k_j/m}$。定义
$$
f=\sum_j z_j h_{2j},\qquad g=\sum_j z_j\sqrt{2j/(2j-1)}\,h_{2j-2},\qquad
L(u)=E_{R_u}\prod_i(1+f(Z_i)).
$$
有 $L(0)=1$，$\|f\|_2^2=k/m,\ \|g\|_2^2\le2k/m,\ \|f'\|_2^2=2d/m,\ \|f''\|_2\le2d/\sqrt m$。用协方差求导公式，或直接对第 2 节首式系数比较，
$$
L'(u)=\tfrac12\sum_{i\ne j}D_{ij}E_{R_u} f'(Z_i)f'(Z_j)
\prod_{l\ne i,j}(1+f(Z_l)).
$$

## 3　一次分部积分保留每行的平方和

对不含 $Z_i$ 的多项式 $V$ 有
$$
E_{R_u}[f'(Z_i)V]=u\sum_{l\ne i}D_{il}E_{R_u}[g(Z_i)\partial_l V].
$$
因为 $xg(x)-g'(x)=f'(x)$，对 $Z_i g(Z_i)V$ 作高斯分部积分，$i$ 项与 $g'$ 抵消。代入 $L'$。

命中 $j$ 的部分用 (2)，绝对值至多
$$
\tfrac12\sum_{i\ne j} D_{ij}^2\,\|g\|_2\|f''\|_2\, e^{k/2}
\le C^d m^{-1}\sum_{i\ne j}D_{ij}^2.
$$
其余部分对每个 $i$，除去 $u/2$ 后恰为下列多项式的二次系数乘 2，
$$
T_i(v)=E_{R_u}\,g(Z_i)\prod_{l\ne i}
 \{1+f(Z_l)+vD_{il} f'(Z_l)\}.
$$
令 $s_i^2=\sum_{l\ne i}D_{il}^2$。奇偶正交与 (2) 给出
$$
|T_i(v)|\le\|g\|_2\exp\{k/2+|v|^2s_i^2d/m\}.
$$
当 $s_i>0$，在 $|v|^2=m/(s_i^2d)$ 上取 Cauchy 系数界，得二次系数至多 $C^d s_i^2/m$，$s_i=0$ 时该系数为零。因此
$$
|L(1)-1|\le C^d m^{-1}\sum_i s_i^2 .
$$
先在各 $z_j$ 上用 Cauchy 系数界，再除以 $\sqrt{N_{\boldsymbol k}}$。额外因子至多
$$
\frac{\prod_j(m/k_j)^{k_j/2}}{\sqrt{N_{\boldsymbol k}}}
\le e^{k/2},
$$
这里略去零部件，使用 $k_j!\le k_j^{k_j}$ 以及 $m!/(m-k)!\ge(m/e)^k$（前 $k$ 个最大因子的几何平均至少为全部 $m$ 个的几何平均）。乘回 $\epsilon^d$ 即得 (1)。

## 4　为什么可以按支撑数拆分概率

设 $A_0$ 是任何对各坐标翻号、任意交换都不变的事件。对 $\epsilon<1$，$N(0,R)$ 对独立标准正态的密度比平方可积，因为 $2R^{-1}-I$ 正定。多元 Hermite 乘积是完备系。简证为正交于所有多项式的平方可积函数乘标准高斯测度后，其指数变换为整函数，原点的所有导数为零，故特征变换为零。按翻号和排列分组，Parseval 给出绝对收敛的式子
$$
P_R(A_0)-P_I(A_0)=\sum_{\boldsymbol k}
 E_R P_{\boldsymbol k}\ E_I[\mathbf1_{A_0}P_{\boldsymbol k}].\tag{3}
$$
对 $k=2$ 把所有次数一起保留，恰为所有“只有一对相关”的概率差之和。事实上逐乘积看，支撑为 $\{i,j\}$ 的系数只依赖该对边际，只有这一对相关的模型在其他非空支撑上的系数为零。以下 [104](104-ballot-projection.md) 专门估计 $k\ge3$ 的第二个因子。控制 (3) 时，$d$ 的分拆数不超过有序拆分数 $2^{d-1}$。
