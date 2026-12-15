# 875　星形余量中的双路径因子

2026-12-15。解析证明草稿，待独立复核。用 [874](874-double-path.md) 的 $t_i=\alpha w_i$、$\delta=1-\alpha$、$d^2=\delta^2+\sum_i t_i^2$。本篇及下篇用尺度
$$
 y_i=t_i/d,\qquad 0<y_i\le1,\quad \sum_i y_i\le1/d,\quad \sum_i y_i^2\le1 .
$$
取 $1/(32\log(e/d))\le\beta\le1/16$。对 [866](../862-868/866-star-square-sum.md) 的星形模型，若中心权重不超过任一相邻叶子权重且
$$
 \ell=\log(e/d),\qquad \sum_j r_j^2\le 2^{-96}/\ell^2 ,
$$
则
$$
 \boxed{\quad
 \alpha-F_\star\ge2^{-24}\delta\sum_j r_j^2(y_0 y_j)^{1+\beta}.
 \quad} \tag{1}
$$

## 1　负部

对每条非零边取 [864](../862-868/864-two-negative-parts.md) 的记号、对称核、两个有向积分以及正负部 $\mathcal P,\mathcal N$。其中 $s\le t$ 是中心与指定叶子的质量，$p=s+t$，$B$ 是 $p$ 与其余各单项质量的最大值，$H=\min(\log(e/t),1/r^2)$。本篇只使用上述平方和条件，写 $\epsilon=2^{-48}/\ell$，$\tau^2\ge1-\epsilon^2$。

由 [871 式 (2)](../869-873/871-normalized-star.md) 的核估计，负部只出现在 $|V|>\max(u,\tau)$，$u=\max(q,b)$。该核估计仅用 $\tau^2\ge1-2^{-48}$。另有 $z\le4(1+u)(1-W)$ 和 $W^{-4}\le2^8e^{4u^2}$。按 864 第 2 节及 871 第 2 节的直接比较，得到
$$
 K(x)(-D_\tau)_+
 \le 2^{16}r x\Delta(1-W) W^3 e^{16 V^2}
     \mathbf1_{\{|V|>\tau\}}
 \begin{cases}
 e^{-x^2}&\text{中心到叶子},\\
 e^{-r^2x^2}\min(1,G(x)/t)&\text{叶子到中心}.
 \end{cases}
$$
确实，先用 $|D_\tau|\le16rxz$ 和 $J\le(\Delta/W)\min(1,G(x)/U)$，再以 $\mathbf1_{\{|V|>u\}}\le e^{16V^2-16u^2}$ 吸收 $(1+u)$、$W^{-4}$ 和第一行的密度比。用 874 式 (5)，两行分别取 $a=t,s$。积分并乘回 $sr,tr$ 后得
$$
 \mathcal N\le 2^{-72}st r^2\delta B^3 H. \tag{2}
$$

## 2　中心到叶子的主项

取 $W/4\le G(x)\le W/2$，$|V|\le1/4$。由 871 式 (2)，对称核至少为零偏移核的四分之一。由 $x\ge1/2$、$z\ge1-W$、$0\le x-rz\le x$，
$$
 D_\tau(x,rz,0)
 \ge \tfrac12 r(1-W)\phi(x)G(x)^\eta,\qquad \eta=2^{-92}/\ell^2 .
$$
这里 $1-e^{-2xrz/\tau^2}\ge r(1-W)/2$，$\phi_\tau(x-rz)\ge\phi(x)e^{-\eta x^2/2}$。因 $0<p/d\le2$，$\eta\le\beta$ 及 $\ell^{-2}\log(1/d)\le1$，
$$
 (p/4)^\eta=(d/4)^\eta(p/d)^\eta\ge\tfrac14(p/d)^\beta .
$$
在该区间 $K\ge\Delta/(4W)$，而 $\int\phi(x)\,dx=W/8$。这里保留完整的 $\Delta$，不将其替换成 $t$。代入并用 [874 式 (6)](874-double-path.md)，得到
$$
 \mathcal P\ge 2^{-10}s r^2(p/d)^\beta\,
        \mathbb E[\Delta(1-W)\mathbf1_{\{|V|\le1/4\}}]
 \ge 2^{-21}st r^2\delta d^{-2}(p/d)^\beta . \tag{3}
$$

## 3　另一个下界抵消 (2)

置 $c=\delta+B$，有 $d^2\le c\le1$，因为 $\sum_i t_i^2\le B$。若 $B=p$，则 (3) 给出 $\mathcal P\ge2^{-21}st r^2\delta B^\beta$。因 $t\ge B/2$，有 $H\le 2/B$，足够控制 (2)。以下设 $B>p$，取一个外部位置 $l$，质量为 $B$。

删除 $l$ 后，其余表（不含中心和指定叶子）的总质量不超过 $1-c$。由 [865 第 1 节](../862-868/865-star-positive.md)，概率至少 $c/2$ 时所有允许偏移 $v>0$ 同时满足 $Q_v^{-l}\le2v/c$。加上 $|V_0|=|V-c_l X_l|\le1/8$ 的限制，概率仍至少 $c/4$。超出该区间的概率至多
$$
 2e^{-1/(128\epsilon^2)}\le c/4
$$
因为 $c\ge d^2$，而 $1/(128\epsilon^2)=2^{89}\ell^2\ge\log(8/d^2)$。

在上述事件内，若还满足 $B\le W\le4B/c$ 与 $|X_l|\le z_{B/2}$，则
$$
 D_\tau(q,b,V)\ge \tfrac18 B^{1/32}D_\tau(q,b,0)
 \quad (x>z). \tag{4}
$$
为证此式，$W\ge e^{-z^2}/4$ 给出 $z_{B/2}^2\le2z^2+2\log(32/c)$。又 $\log(32/c)\le\log32+2\log(1/d)\le6\ell$。所以
$$
 |V|\le1/8+\epsilon z_{B/2}\le1/8+z/8+1/32 .
$$
若 $u<\tau$，则 $z\le u<1$，用 [788 式 (1)](../788-797/788-shifted-kernel.md) 即可。若 $u\ge\tau$，则 $|V|\le u/2$，且 $V^2/(2\tau^2)\le 1/8+4\epsilon^2\log(2/B)$，用 864 式 (2) 得 (4)。

先要求 $B/2\le p_l\le B$，概率为 $B/2$，此时 $W=Q_{p+B}^{-l}\in[B,4B/c]$。重复 [865 式 (5)](../862-868/865-star-positive.md) 的区间积分，将其中事件概率下界换成 $c B/8$，由 (4) 得
$$
 \mathcal P\ge2^{-14}st r^2 c\delta B^{1+3/32}. \tag{5}
$$
若 $H\le128\log(16/(cB))$，则 $H\le2^{11}/(cB)$。由于 $c\ge d^2$ 且 $c\ge B$，需要保留 $c$ 的大小。直接用 $c\ge B$ 给出
$$
 H\le128\log(16/B^2)\le 2^{11}B^{-1/2}.
$$
末步用 $\log(1/B)\le 2/(e\sqrt B)$。因 $c B^{1+3/32}\ge B^{2+3/32}$，由 (5) 得 $\mathcal P\ge2^{-25}st r^2\delta B^3 H$。

若 $H>128\log(16/(cB))$，改为对 $p_l$ 要求
$$
 Q_{t+B}^{-l}<p_l\le Q_{p+B}^{-l}.
$$
如 865 第 4 节，该区间长度至少为 $s$，且在叶子到中心的方向上 $U\le2t/c$，$W\in[B,4B/c]$，$p_l>B$。对 $\sqrt H/4\le x\le\sqrt H/2$ 有 $2t/c\le G(x)\le B/2$、$K\ge1/2$、$rx\le1/2$。用 (4) 并按 865 第 4 节积分，概率下界取 $c s/4$，得到
$$
 \mathcal P\ge2^{-12}st r^2 c\delta B^{1+3/32}H
 \ge 2^{-12}st r^2\delta B^3H .
$$

故各情形都有 $\mathcal N\le\mathcal P/2$。与 (3) 合并，使用 $st/d^2=y_0y_j$、$p/d=y_0+y_j\ge y_0y_j$，乘子已计入。对所有非零边相加即得 (1)。
