# 301　用子集内的平均相关平方代替逐行数邻居

2026-12-13。解析证明草稿。沿用 [297](../297-300/297-compatible-tuples.md) 的门槛网格，改动它对相关阵的假设。[304](304-free-augmentation.md) 给出结论和允许任意添加一批检验的例子。

## 1　参数和两个条件

原系统有 $m$ 个单位方差的联合中心高斯投影，相关阵 $R_{\rm mat}$ 允许奇异。取单位向量 $u_i$ 使 $\rho_{ij}=\langle u_i,u_j\rangle$，记 $a_{ij}=|\rho_{ij}|,\ \sigma_{ij}=\sqrt{1-a_{ij}^2}$。双侧 p 值为 $G(|Z_i|)$，其中 $G(x)=2\bar\Phi(x)$。写
$$
 t=\alpha/m,\quad T=\log(1/t),\quad \delta=1-\alpha,\quad
 \mu=10^{-7}\delta^2/T^2,\quad M=\max_i\sum_{j\ne i}a_{ij}.
$$
取 $0<\beta\le1$，整数 $D\ge1$ 和实数 $K$，满足
$$
 10^5 DT^2/\delta^2\le K\le\min(t^{-1/200}, t^{-\beta/72}).
 \tag{1}
$$
下文均取 $t$ 充分小，所有估计对满足条件的参数一致。令 $\gamma=\beta/12$。原始相关阵只需满足
$$
 tM\le t^\beta,\qquad
 A(S):=\frac1{|S|^2}\sum_{j,k\in S}\rho_{jk}^2\le\gamma^4
 \quad (|S|\ge D). \tag{2}
$$
第二项包括对角。它只需对恰有 $D$ 个位置的集合核对。的确，对更大集合 $S$ 均匀抽取大小为 $D$ 的子集，记 $S$ 中非对角的相关平方平均值为 $v$，抽到的 $A$ 的均值为 $1/D+(1-1/D)v\ge A(S)$。若 $D>m$ 则此条件为空。

常用后果有
$$
 \mu^{-1}\le100K,\quad DT^2\le K,\quad
 \eta=\frac{\log K}T\le 1/200,\quad
 \gamma\ge6\eta,\quad\mu=o(\gamma^2),\quad
 tM\,t^{-2\gamma}\le K^{-60},\quad tM\,t^{-4\gamma}\le K^{-48}.
 \tag{3}
$$
最后两项分别利用 $\beta-2\gamma=5\beta/6,\ \beta-4\gamma=2\beta/3$。在 [300 式 (2)](../297-300/300-row-tradeoff.md) 中，逐行计数从 $\mu$ 开始。这里在 $\mu<a_{ij}\le\gamma$ 的范围内可以有远多于 $D$ 个伙伴。

## 2　真正大的相关，连同自身计数

写 $P_j=u_ju_j^\top$。在对称矩阵的 Frobenius 内积下有
$$
 \langle P_j,P_k\rangle_F=\rho_{jk}^2,\qquad
 \left\||S|^{-1}\sum_{j\in S}P_j\right\|_F^2=A(S).
$$
对任意单位向量 $v$，满足 $|\langle v,u_j\rangle|>\gamma$ 的位置严格少于 $D$ 个。否则取其中 $D$ 个为 $S$，对 $vv^\top$ 作内积，结果大于 $\gamma^2$，违反 (2) 及 Cauchy 不等式。对 $v=u_i$，这项计数包含自身。

按 [298](../297-300/298-moving-scales.md) 的同样距离取 $s_0=K^{-4}$ 和半径 $q_0,q_1,q_2$。用 $\sigma_{ij}<s_0$ 的边取连通分量。$\sigma_{ij}=\|P_i-P_j\|_F/\sqrt2$ 满足三角不等式。每个分量人数至多 $D$。否则可沿树取 $D$ 个相连的位置，距起点均至多 $Ds_0=o(1)$，与起点的绝对相关均超过 $\gamma$，矛盾。每个分量直径至多 $Ds_0$。

允许把任意一些这样的分量各自合并到其中一个代表，代表权重 $w_i$ 等于原成员数，质量为 $t_i=w_i t$，其余位置权重 1。再允许取任意子系统和任何只缩小绝对相关的合法高斯模型。以下将当前绝对相关写成 $a'_{ij}$。每项 $w_i\le D$，原来的 $M$ 仍是每行未加权绝对相关和的上界。凡 $a'_{ij}\ge1/2$，该代表的全部原成员到 $u_i$ 的绝对相关都超过 $\gamma$。这是因为可调号使成员和代表的单位向量之差至多 $\sqrt2 Ds_0$。于是
$$
 \sum_{j:\ a'_{ij}\ge1/2}w_j\le D .\tag{4}
$$

## 3　合并后随机抽取一列位置

取当前子系统的任意一批位置 $J$，总权重 $W=\sum_{j\in J}w_j\ge D$。令 $S$ 为其全部原成员。由 (2) 及三角不等式，
$$
 \frac{\left(\sum_{j,k\in J}w_jw_k(a'_{jk})^2\right)^{1/2}}{W}
 \le \left\|\sum_{j\in J}\frac{w_j}W P_j\right\|_F
 \le \sqrt{A(S)}+\sqrt2 Ds_0
 \le 1.02\gamma^2 .
 \tag{5}
$$
最后一步用 $D s_0\le K^{-3}$ 及 $\gamma\ge6\log K/T,\ T^2\le K$。即使缩小相关后的投影表示改变，第一步仍由逐项比较得到。

取 $\ell=\lceil50/\beta\rceil$，从 $J$ 中以概率 $w_j/W$ 独立有放回抽取 $\ell$ 次。对抽出的下标列 $I=(i_1,\ldots,i_\ell)$，令 $\Gamma_I$ 为相应协方差矩阵，抽到重复位置仍按重复项定义。由 (5)，
$$
 \mathbb E\|\Gamma_I-I_\ell\|_F^2
 \le\ell(\ell-1)(1.02\gamma^2)^2 .
$$
由 Markov 不等式，至少 $1-(1.02/1.2)^2>1/4$ 的抽样权重满足
$$
 \|\Gamma_I-I_\ell\|_{\rm op}
 \le\|\Gamma_I-I_\ell\|_F\le 1.2\ell\gamma^2
 \le 17\beta/40=:u<1 .\tag{6}
$$
最后一步用 $\ell\le51/\beta$。这样的列自动没有重复下标，因为重复会产生零特征值。等价地，满足中间 Frobenius 范数条件的有序列的权重乘积之和至少为 $W^\ell/4$。这是对每个固定 $J$ 的确定性结论，所以也适用于从样本选出的 $J$。下篇估计联合概率时将先对固定的下标列求概率。
