# 224　同时数一行内的伙伴对

2026-12-13。解析草稿，未独立复核。以下为严格反例的必要条件。用到 [217 第 1、2 节](217-standalone.md) 和 [221 第 2 至 5 节](221-group-count.md)。

## 1　问题和参数

统一取 $\gamma=4/5,\ w_0=\alpha^\gamma,\ \delta=10^{-5}$，令 $\alpha\downarrow0$。各原始权重 $w_i\ge w_0$，和为 1。对任意边际方差为 1 的联合中心高斯向量，令 $p_i=2\Phi(-|Z_i|)$。非空集 $S$ 成功指其中每个 $p_i\le\alpha\sum_{j\in S}w_j$。假设沿某序列，有成功集的概率 $F>\alpha$。先把完全相同或反号的投影合并，保留其总权重。此操作不改变拒绝事件。无需在每个水平上取项数最少者。

记 $a=G^{-1}(\alpha),\ G=2\bar\Phi,\ \lambda(r)=(1-r)/(1+r)$，$r_{ij}=|\rho_{ij}|$，$\sigma_{ij}=\sqrt{1-r_{ij}^2}$。所有幂次误差 $o(1)$ 都要求在允许的指标和模型上一致。固定次幂的 $a$ 或 $\log(1/\alpha)$ 可计入 $\alpha^{-o(1)}$。

沿用 217 的局部规则。给定参考投影绝对值 $x$，调号后各绝对投影为 $|r_{ij}x+V_j|$，残差独立于 $x$。只保留斜率至少 $(2a)^{-2}$ 且正向达标的项。含参考项的最大成功质量 $Q(x)$ 在没有这种集合时置零。令 $X$ 为首次 $Q(x)>0$ 的位置，$b_i$ 为其中位数，
$$
P_i=G(b_i)/\alpha,\qquad D_i=1-\mathbb E\int_X^\infty\frac{2\phi(x)}{\alpha Q(x)}\,dx.
$$
217 第 2 节给出 $\sum_iw_i D_i\le K a^4\alpha$，并给出 221 式 (1) 的另三条估计。参数变化仅需将分位数上界改成 $G^{-1}(3\alpha w_0/4)\le1.35a<2a$，因为 $1+\gamma<1.35^2$。这些步骤没有用 $2\gamma<1$。

## 2　分组阶段保留的界

取 $d=a^{-6},\ h=a^{-10}$。221 第 2 至 4 节的带内转移和邻域比较适用。具体而言，

- $D_i\le K a^4\alpha^{1-\gamma}$ 仍比 $a$ 的任意固定负幂小。标准化残差超过 $4a$ 的并集界只需 $\alpha^{-\gamma}G(4a)=o(1)$。
- 邻域质量 $W_i(u)=\sum_{\sigma_{ij}\le u} w_j$ 满足 $0.9W_i(3d)\le P_i\le2W_i(d)$。若 $\sigma_{ij}\le d$，对该邻域全部参考项求和给出 $\min(W_i(d)\sigma_{ij},w_0)\le K a^K\alpha$。因 $1-\gamma>0$，得到 $\sigma_{ij}\le K a^K\alpha^{1-\gamma}=o(d)$，故距离至多 $d$ 构成等价关系。距离三角不等式来自两个秩一投影矩阵之差的 Frobenius 范数。

各组权重记为 $W_C$，直径记为 $s_C$，代表选取组内 $D_i$ 最小的项。置 $d_C=D_i+\alpha^{100}$。于是
$$
 W_Cs_C\le K a^K\alpha,\qquad
 0.9W_C\le P_i\le 2W_C,\qquad
 \sum_C W_Cd_C\le \alpha^{1-o(1)} . \tag{1}
$$
在以下计数中以 $i,j,k$ 直接指代表，权重 $W_i$ 等于组重。写
$$
 x_i=1+\frac{\log W_i}{\log\alpha},\quad
 E_{ij}=\max(x_i,x_j)+\lambda(r_{ij})\min(x_i,x_j),\qquad 1\le x_i\le1.8.
$$
强边为 $r_{ij}\ge\delta$。以 $i$ 为参考，对强边在该行共同的残差空间中取事件
$$
 T_{ij}=\{b_i\sqrt{\lambda(r_{ij})}-4h\le V_j/\sigma_{ij}
       \le b_i\sqrt{\lambda(r_{ij})}-3h\}.
$$
221 第 5 节使用的整组带内比较要求 $s_C=o(dh/a^K)$ 对每个固定 $K$ 成立，以及 $\delta$ 为正常数。二者均成立。残差与代表之差的标准差至多 $\sqrt2 s_C$，斜率差同样至多 $\sqrt2 s_C$，在 $[a,2a]$ 偏离 $dh/4$ 的例外仍可控制在 $\alpha^{100}$ 内。故对任意一行内的强边伙伴子集 $J$，
$$
 \mathbb E\min\left(1,\sum_{j\in J}\frac{W_j}{W_i}\mathbf1_{T_{ij}}\right)
 \le K a^K d_i,\qquad
 P(T_{ij})=\alpha^{x_i\lambda(r_{ij})+o(1)}. \tag{2}
$$
第二式由 $b_i^2/2=x_i\log(1/\alpha)+O(\log a)$ 得出。把每条边指向权重较小者，同权按下标。令 $x_i\le x_j$，在 (2) 只取 $j$ 并乘 $W_i$，即得 $\alpha^{E_{ij}-1+o(1)}\le\alpha^{1-o(1)}$。因此所有强边 $E_{ij}\ge2-o(1)$。由 $E_{ij}\le 3.6/(1+r_{ij})$ 得全部代表之间 $r_{ij}\le0.8+o(1)<0.81$。

## 3　利用全矩阵计数的平方根

定义
$$
 M=\max\left(1,\sum_{i<j:\ r_{ij}\ge\delta}\alpha^{E_{ij}-2}\right).
$$
以下证明 $M\le\alpha^{-o(1)}$。沿用 [218](218-global-count.md) 将每行出边按 $x_j,r_{ij}$ 分格，边长至多 $1/\log(1/\alpha)$。固定一非空格 $J$，有 $N$ 个伙伴，取其中一条边的参数 $y=x_j,\ r=r_{ij}$ 作格子代表。写 $x=x_i,\ s=x\lambda(r)$。有 $x\le y$ 及
$$
 Y=\sum_{j\in J}(W_j/W_i)\mathbf1_{T_{ij}},\qquad
 \mathbb E Y=N\alpha^{y-x+s+o(1)} .
$$

对不同的 $j,k\in J$，再将 $t=r_{jk}$ 分格，在 $\delta$ 处分开。对 $t\ge\delta$，同一小格内的有序对数至多为
$$
 \min\left(N^2,\ 2M\alpha^{2-2y/(1+t)-o(1)}\right)
 \le \sqrt{2M}\,N\alpha^{1-y/(1+t)-o(1)} . \tag{3}
$$
因为 $E_{jk}=2y/(1+t)+o(1)$，第一步可用整个矩阵的计数。对 $t<\delta$，用 $N\le\alpha^{1-y-o(1)}$ 即得同一形式，右端另乘 $\alpha^{-1.8\delta}$ 即可。这一步对整格的有序对使用一次计数。

令 $L=1+t-2r^2,\ L_*=\max(L,1/100)$。标准化残差之和的方差至多为 $2L/(1-r^2)+O(1/\log(1/\alpha))$，因为调号后伙伴间协方差至多为 $t$，并且 $r\le0.81$。若两带同时命中，该和至少为 $2\sqrt{2s\log(1/\alpha)}(1-o(1))$。得到
$$
 P(T_{ij}\cap T_{ik})\le
 \alpha^{s+s(1-t)/L_*-o(1)}. \tag{4}
$$
为处理几乎为零的方差，可先在 $L$ 上加 $C/\log(1/\alpha)$ 使方差上界严格为正。用 $2(1-r^2)=L+1-t$ 和 $1-t\ge0.19$，所得指数至少为右侧所取的指数减 $o(1)$。方差恰为零时事件不可能。

[有理数检查](checks/audit_four_fifths_bounds.py) 中的 occupancy 在 $[0,0.81]^2$ 上验证
$$
 \frac1{1+t}-\lambda(r)\frac{1-t}{L_*}\le\frac{27}{50}. \tag{5}
$$
每个矩形上按各因子的单调性用端点控制，见[输出](results/four-fifths-bounds-checks.txt) 的 223 个终端矩形。令 $A=\lambda(r)(1-t)/L_*$。若 $A\le1$，则 $y-x+xA\ge yA$。若 $A>1$，则左侧至少为 $y$。由 (5) 和 $y\le1.8$，
$$
 y-x+xA+1-y/(1+t)-1.8\delta\ \ge\
 1-1.8(27/50+\delta)>1/40 .
$$
现在把 (3)、(4) 乘 $\alpha^{2(y-x)+o(1)}$，除以 $\mathbb EY$，再对 $t$ 的格子求和。对角线贡献至多为 $\mathbb EY$，故
$$
 \mathbb E Y^2\le \mathbb EY(1+\sqrt M\,\alpha^{1/40-o(1)}).
$$
由 $\min(1,Y)\ge Y/(1+Y)$ 及柯西不等式，
$$
 \mathbb EY\le(2+\sqrt M\,\alpha^{1/40-o(1)}) K a^K d_i .
$$
乘 $W_i$ 后每条边贡献 $\alpha^{E_{ij}-1+o(1)}$。对各格及各行求和，由 (1) 得 $M\le1+\alpha^{-o(1)}(2+\sqrt M\,\alpha^{1/40-o(1)})$。用 $\sqrt M\le M$ 即得
$$
 \boxed{\sum_{i<j:\ r_{ij}\ge\delta}\alpha^{E_{ij}-2}\le\alpha^{-o(1)}.}\tag{6}
$$

本篇只选择代表来计数。没有预设把每组替换为代表后拒绝概率仍大于 $\alpha$。
