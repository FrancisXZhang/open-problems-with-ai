# 773　把门槛外的高斯投影耦合到独立标准正态

2026-12-15。解析证明草稿，待独立复核。用 [770](770-root-moments.md) 的独立旧表，取尺度 $s\downarrow0$。假定
$$
 \max a_i\le M=s^{3/4},\qquad
 s\le h\le2M,\qquad L+h\le G(4).
$$
令 $W=Q_h,\ S=S_h$，以及 $Z=\sum c_i X_i+\tau N$，$\sum c_i^2+\tau^2=1$。考虑 [752](../744-761/752-weighted-exponential.md) 两种概率测度中的任一种，
$$
 d\nu=\mathbf1_A\frac W h\,d\Pr,\qquad
 \text{或}\quad d\nu=\mathbf1_A\frac{W-Q_u}{h-u}\,d\Pr,\quad 0<u<h.
$$
在 $\nu$ 下可以构造标准正态 $Z'$，使它独立于 $S$ 和全部内部数据（即属于 $S$ 的标签及其变量），并且
$$
 \boxed{\quad
 \mathbb E_\nu|Z-Z'|^2\le C s^{1/3},\qquad
 \nu(|Z|>100z_s)+\nu(|Z'|>100z_s)\le C s^8 .
 \quad} \tag{1}
$$
所有偏移不超过 $h$ 的门槛只依赖内部数据和 $S$，故也与 $Z'$ 独立。常数均为绝对常数。

## 1　内部所占的方差

两种测度给 $(S,W)$ 相同的分布，见 752 第 2 节。由 [746 式 (2)](../744-761/746-forced-membership.md)，
$$
 \nu(j\in S)=\mathbb E_{\nu_{h+a_j}^{(-j)}} Q_{h+a_j}^{(-j)}\le C M .
$$
最后用 770 式 (1)。故 $v=\sum_{j\in S}c_j^2$ 满足 $\mathbb E_\nu v\le CM$。给定 $S$，内部的绝对值上界由独立截断到 $|X_j|\ge z_W$ 的正态给出，具体指坐标不减函数的期望上界。第二种测度中的额外因子 $W-Q_u$ 关于内部绝对值不增，因此也适用。符号独立均匀。于是
$$
 \mathbb E_\nu\left|\sum_{j\in S} c_j X_j\right|^2
 \le C z_s^2\mathbb E_\nu v\le C M\ell(s).
$$

## 2　外部的联合耦合

给定 $S$ 及内部数据，外部是独立高斯变量条件于 [746 第 2 节](../744-761/746-forced-membership.md) 中的外部事件。外部限制关于绝对值向下封闭。按固定次序，用独立均匀数逐一生成各绝对值的条件分位数。每步对尚未生成的绝对值积分，得到当前绝对值相对于半正态的不增权重。因此用同一批均匀数生成未加条件的半正态 $|X'_j|$ 时，逐项有 $|X_j|\le |X'_j|$。给每对配上同一独立均匀符号。$X'_j$ 在此条件下相互独立标准正态。

每个外部 $p_j$ 的边际与均匀分布的总变差距离至多 $C(W+a_j)$。为证这点，先限制到 $p_j>W$，代价为 $W$。在所有外部 p 值都大于 $W$ 后，把它们平移缩放到单位区间，条件就是质量 $a_i/(1-W)$ 的独立表接受。只要求删除 $j$ 后的表接受时，$j$ 仍均匀。再要求全表接受，删除的条件概率为
$$
 \frac{a_j}{1-W-\sum_{i\notin S}a_i+a_j}
 =\frac{a_j}{1-h-L+a_j}\le2a_j .
$$
故总变差界成立。两边四阶矩由上述单调耦合有统一上界，因而
$$
 \mathbb E[(X'_j-X_j)^2\mid S,\text{内部}]
 \le \mathbb E[(X'_j)^2-X_j^2\mid S,\text{内部}]
 \le C\sqrt{W+a_j}.
$$
末步可对边际分布之差的全变差测度用 Cauchy–Schwarz。

给内部下标另取全新的独立标准正态 $X'_j$，令 $Z'=\sum_j c_j X'_j+\tau N$。其条件分布恒为标准正态。外部误差交叉项由符号独立消失，再用 770 式 (1) 给 $\mathbb E_\nu W\le C M$。合计误差至多 $C(M\ell(s)+\sqrt M)\le C s^{1/3}$，得 (1) 第一式。

## 3　足够远的尾部

770 式 (1) 取 $p=32$ 给 $\nu(W>s^{1/2})\le C s^8$。在剩余部分取 $\lambda=z_s/10$，有 $\lambda\le z_W/4$ 对充分小 $s$ 成立。沿用 [759 第 2 节](../744-761/759-unequal-pair.md) 的指数矩证明，保留 $W\le s^{1/2}$ 的指示量。具体地，内部超出量的 $\lambda$ 阶指数矩至多 $4/3$，对每个 $k$ 元集 $J$，用 746 式 (4) 得
$$
 \mathbb E_\nu\left[\mathbf1_{\{W\le s^{1/2},\,J\subseteq S\}}
               e^{k\lambda z_W}\right]
 \le \sup_{0<w\le s^{1/2}}(w e^{\lambda z_w})^k\le1 .
$$
这里只用 $(S,W)$ 的共同分布。按 752 的乘积展开求和，得
$$
 \mathbb E_\nu[\mathbf1_{\{W\le s^{1/2}\}}e^{\lambda|Z|}]
 \le C e^{\lambda^2/2}.
$$
因此该区域 $|Z|>100z_s$ 的概率至多 $C e^{-(10-1/200)z_s^2}=O(s^8)$。$Z'$ 用标准正态尾界即可。
