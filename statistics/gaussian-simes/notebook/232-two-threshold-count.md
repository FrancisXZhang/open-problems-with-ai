# 232　从较轻的一组看较重的一组

2026-12-13。证明草稿，未经独立审查。本文用两个不同门槛加强 [224](224-partner-pairs.md) 的全矩阵计数。只用原系统接近等号，不假设代表系统也接近等号。

## 1　分组

沿用 [228](228-four-fifths.md) 的 $F,V,a$。写 $G=2\bar\Phi,\ z(q)=G^{-1}(\alpha q),\ A=\log(1/\alpha)$。本篇至 235 固定
$$
 \gamma=9/10,\quad U=1+\gamma,\quad \delta=1/200000,\quad w_0=\alpha^\gamma.
$$
沿 $\alpha\downarrow0$，设原始权重之和为 1，均至少 $w_0$，且 $F\ge\alpha-a^2\alpha^2$。先精确合并相同或反号的项。以下 $o(1)$ 一律在允许的指标和模型上一致，固定次幂的 $a$ 和 $A$ 可计入 $\alpha^{-o(1)}$。

使用 [217 第 1、2 节](217-standalone.md) 的局部规则。固定参考项，其他方向调号为与它的内积非负。给定参考绝对投影 $l$，其他同向投影为 $r_jl+V_j$，$V_j$ 为正交高斯残差。只允许斜率至少 $(2a)^{-2}$ 的项在正方向成功。$X_i$ 是首次有含参考项的局部成功集的位置，$b_i$ 为其中位数，$P_i=G(b_i)/\alpha$，$D_i$ 为该文定义的局部余量。此处 $z(3w_0/4)\le1.4a$，仍小于 $2a$。由 217 式 (2) 前的不等式和 [228 第 2 节](228-four-fifths.md)，
$$
 \sum_i w_i D_i\le K a^4\alpha,\quad
 D_i\le K a^4\alpha^{1-\gamma},\quad
 \mathbb E |X_i-b_i|\le K a^2 D_i .
$$

按 [221 第 2 至 5 节](221-group-count.md) 和 [224 第 2 节](224-partner-pairs.md) 分组。那里只要求上式、$1-\gamma>0$、$z(3w_0/4)<2a$ 及固定正的强边截点。具体地，$a^{-6}$ 邻域内距离至多 $Ka^K\alpha^{1-\gamma}$，故邻接成等价关系。每组取 $D_i$ 最小者为代表，以下下标指代表。$W_i$ 是组重，$s_i$ 为到本组代表的最大距离，距离为 $\sqrt{1-\rho^2}$。置
$$
 d_i=D_i+\alpha^{100},\qquad x_i=1+\log W_i/\log\alpha\in[1,U].
$$
有
$$
 \sum_i W_i d_i\le\alpha^{1-o(1)},\quad W_i s_i\le\alpha^{1-o(1)},
 \quad P_i=(1+o(1))W_i . \tag{1}
$$
最后一式作一个小加强。221 第 3 节的下界在 $z(W_i)+a^{-3}$ 达标，故 $P_i\ge(1-o(1))W_i$。上界论证中 $\mathbb E\min(1,M_*/P_i)\le K a^K D_i$，可把 $M_*\le P_i/4$ 改成 $M_*\le P_i/a$，同时 $G(X_i)/\alpha=(1+o(1))P_i$。于是 $W_i\ge(1-o(1))P_i$。这里是在分组成立后用同一论证，两种邻域的权重已经相同。

记 $r_{ij}=|\rho_{ij}|$，强边指 $r_{ij}\ge\delta$。由 221 第 5 节单条边的带内比较仍有 $E_{ij}\ge2-o(1)$，其中 $E_{ij}=\max(x_i,x_j)+\frac{1-r_{ij}}{1+r_{ij}}\min(x_i,x_j)$。故 $r_{ij}\le\gamma+o(1)<0.91$，这也适用于弱边。

## 2　一个参考项的所有更重伙伴

将强边从较轻组指向较重组，同权按下标。取参考组 $i$，对任意出边 $ij$，写 $x=x_i\ge y=x_j$，$r=r_{ij}$。定义
$$
 f_x(y,r)=\frac{(\sqrt y-r\sqrt x)_+^2}{1-r^2},\qquad
 J_{ij}=x+f_x(y,r).
$$
这是 [225](225-triangle-cost.md) 的对称两项指数。以下定向与 224 反过来。

因为有出边，$W_i\le1/2$。固定 $l=z(3W_i/2)$。由 (1) 与风险率上界 $2a$，有 $l\le b_i-c/a$。定义同一残差空间内的事件
$$
 T_{ij}=\{r_{ij}l+V_j\ge z(W_j)+1/a\}.
$$
除去概率至多 $\alpha^{100}$ 的残差，参考组及这些伙伴组内的同向投影与各自代表之差均至多 $a^{-3}$。这是因为调号后一组内方向差至多 $\sqrt2 s_j$，$s_j\le\alpha^{1-\gamma-o(1)}$，联合界只需至多 $\alpha^{-\gamma}$ 项。组内对参考项的斜率至少 $\delta/2$，因为代表满足该下界的两倍且组内距离趋零。

若任一 $T_{ij}$ 发生，两组一起成功。伙伴组已经达到 $z(W_j)$，而 $l-z(W_i+W_j)\ge\log(4/3)/(2a)$。因此 $X_i\le l$。用 (1) 前的绝对偏差界，对任意出边子集 $\mathcal J$ 有
$$
 P\Big(\bigcup_{j\in\mathcal J} T_{ij}\Big)\le K a^3 d_i,\qquad
 P(T_{ij})=\alpha^{f_x(y,r)+o(1)}. \tag{2}
$$
第二式由一维正态尾界和 $z(W_j)=\sqrt{2Ay}+O(\log a/a)$ 得到，分母因 $r\le0.91$ 一致远离零。单取一条边，乘 $W_i$ 并用 (1) 得
$$
 J_{ij}\ge2-o(1),\qquad f_x(y,r)\ge 1/10-o(1). \tag{3}
$$
特别地，在这些边上残差门槛确为正，且与零保持 $\sqrt A$ 量级距离。

## 3　同一行命中两次的代价

设 $M=\max(1,\sum_{i<j:\ r_{ij}\ge\delta}\alpha^{J_{ij}-2})$。按 $y,r$ 以至多 $1/A$ 的格宽划分一行出边，固定一非空格，有 $N$ 个伙伴，取其中的实际参数 $y,r$，记 $s=f_x(y,r)$。令 $Y=\sum_j\mathbf1_{T_{ij}}$，求和限于此格。则 $\mathbb E Y=N\alpha^{s+o(1)}$。

按伙伴间相关 $t=r_{jk}$ 再分格，在 $\delta$ 处分开。对强的伙伴对 $J_{jk}=2y/(1+t)+o(1)$。由总数 $N^2$ 和全矩阵计数取几何平均，格内有序对数至多
$$
 \sqrt{2M}\,N\alpha^{1-y/(1+t)-o(1)} .
$$
对弱的伙伴对用 $N\le\alpha^{1-y-o(1)}$，同一界只需在指数再减 $2\delta$。

置 $L_*=\max(1+t-2r^2,1/1000)$。两标准化残差之和的方差至多 $2(1+t-2r^2)/(1-r^2)+O(1/A)$。同中时二者之和至少 $2\sqrt{2As}(1-o(1))$。按 [224 式 (4)](224-partner-pairs.md) 的推导，
$$
 P(T_{ij}\cap T_{ik})\le\alpha^{s+s(1-t)/L_*-o(1)} .
$$
若方差为零则概率为零。否则可将分母 $1+t-2r^2$ 换成 $1+t-2r^2+C/A>0$，用 $2(1-r^2)=1+t-2r^2+1-t$ 分解，且 $1-t\ge0.09$。

[整数检查](checks/audit_nine_tenths_bounds.py) 的 occupancy 在 $1\le y\le1.9,\ 0\le r,t\le0.91$ 上给出
$$
 1-\frac{y}{1+t}
 +\max\{1/10,f_U(y,r)\}\frac{1-t}{L_*}-2\delta\ \ge\ 1/100 . \tag{4}
$$
这里 $f_U(y,r)$ 对 $y$ 不减，对 $r$ 不增，用下、上端点计算下界。整数平方根向不利方向取整。[输出](results/nine-tenths-bounds-checks.txt) 覆盖 6023 个终端盒。由 (3) 与 $x\le U$ 可代入 $s$，损失 $o(1)$。

相加并用柯西不等式得
$$
 \mathbb E Y^2\le\mathbb E Y(1+\sqrt M\,\alpha^{1/100-o(1)}),\qquad
 \mathbb E Y\le P(Y>0)(1+\sqrt M\,\alpha^{1/100-o(1)}).
$$
由 (2) 乘 $W_i$，对所有行和各行的多项对数个格求和。每条边贡献 $\alpha^{J_{ij}-1+o(1)}$。于是 $M\le1+\alpha^{-o(1)}(1+\sqrt M\,\alpha^{1/100-o(1)})$。用 $\sqrt M\le M$ 即得
$$
 \boxed{\ \sum_{i<j:\ r_{ij}\ge\delta}\alpha^{J_{ij}-2}\le\alpha^{-o(1)}.\ } \tag{5}
$$

这给出 224 所需的 $E$ 计数，因为 $J\le E$。反向代换则没有依据。下文既用 (3) 限制每条边，也用 (5) 数所有边。
