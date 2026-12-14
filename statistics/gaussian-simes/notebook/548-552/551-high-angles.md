# 551　显著性水平接近 1 时直接估计接受概率

2026-12-14。解析证明草稿，待独立复核。使用 [548](548-three-sectors.md) 的几何分解。本篇处理 $0<a\le a_0=0.065$，即 $\alpha\ge G(a_0)$。数值比较见[程序](../checks/check_angle_window.py)的 high 函数和[记录](../results/angle-window-checks.txt)。

记 $p=1-\alpha=H(a)$，$g_0=g(0)$，$\alpha_0=G(a_0)$，$w_0=0.086$。用 $h$ 标记最重的一项，$W=1-w_h$，$\tau=\alpha W$。记接受事件为 $\mathcal A$。沿用
$$
 s=\sin54^\circ,\quad S=\sin66^\circ,\quad c=\cos66^\circ,\quad c'=\cos54^\circ .
$$
要证 $\Pr(\mathcal A)-p\ge0.001p\tau$。

## 1　若 $W\le w_0$

从概率为 $p$ 的事件 $|X_h|<a$ 开始计算。令
$$
 b=z_\tau,\quad b_*=z_{w_0},\qquad
 u=z_{\alpha-\tau},\quad u_*=z_{\alpha_0(1-w_0)},\quad
 M=(c'u_*+a_0)/s .
$$
有 $b\ge b_*,\ u\le u_*$。条件于 $|X_h|=x$ 时，经整体调号及选择两条轻项方向，它们可写为
$$
 d_j x+\sigma_j Y,\quad d_k x-\sigma_k Y
 \qquad (Y\sim N(0,1),\ d_l\in[c,c'],\ \sigma_l=\sqrt{1-d_l^2}).
$$
这里 $Y$ 为有符号坐标，两残差符号相反，因为两条相邻直线位于最重直线的两侧且相应夹角均为锐角。

**损失。** 在 $x<a$ 时若拒绝，至少一个轻项绝对值达到 $b$，故 $|Y|\ge(b-ca_0)/S$。事实上 $(b-d a_0)/\sqrt{1-d^2}$ 的导数与 $bd-a_0$ 同号，$b_* c>a_0$。又 $(b_*-ca_0)/S>b_*$，因此
$$
 \Pr(|X_h|<a,\mathcal A^c)\le p\,G((b-ca_0)/S)<0.748p\tau .
$$
为说明最后一步，$G((b-ca_0)/S)/G(b)$ 随 $b\ge b_*$ 递减。对数求导即可，因为 $g(x)/G(x)$ 递增，其倒数为 $\int_0^\infty\exp(-xt-t^2/2)\,dt$。只需核验 $b=b_*$。

**增益。** 对每个轻项 $j$，取
$$
 a<x<z_{\alpha-t_j}\le u_*,\qquad
 \frac{(d_jx-a)_+}{\sigma_j}<|Y|<\frac{d_j x+a}{\sigma_j},
$$
并选抵消 $d_j x$ 的那个符号。两个轻项选用相反符号，故事件不交。此时 $|X_j|<a$，另一个轻项绝对值至多 $c'u_*+SM<b_*\le b$。任何包含 $j$ 的集合均失败。最重项 p 值大于 $\alpha-t_j$，其余轻项也不能单独达标，所以接受。每个 $x$ 区间在 $|X_h|$ 下的概率是 $t_j$，给定 $x$ 后所选有符号区间长至少 $(1+c)a/S$，且 $|Y|\le M$。由 $p\le2\phi(0)a$，
$$
 \Pr(|X_h|>a,\mathcal A)
 \ge \tau\frac{(1+c)a}{S}\phi(M)
 \ge p\tau\frac{1+c}{2S}e^{-M^2/2}>0.754p\tau .
$$
相减即得 $\Pr(\mathcal A)-p>0.006p\tau$。

## 2　若 $W\ge w_0$

回到第 548 篇式 (2)。对每个 $i$，将 $x$ 分为正、负两侧，均以 $0<x<a$ 计，负侧先交换 $j,k$ 和 $A,B$。于是共有六种有序三元组 $(i,j,k)$。在每侧 $E=x\cot(B/2)$。由 $u-b_i\ge t_k/g_0$、$\max(P,Q)\ge Q$ 和 $V>Q$，
$$
 T(x)\ge
 \frac{b_i-c'x+\min\{t_k/g_0,(c'+c)x\}}{S}. \tag{1}
$$
这里用的是 $Q\ge(b_i+cx)/S$ 和 $U\ge(b_i+t_k/g_0-c'x)/S$，所有分子为正。

以 $H(b_i/S)$ 为基准估计 $H(T)$。记 $l=g_0(c'+c)x$，$r_k=\min(t_k/l,1)$。由 $\alpha_0w_0>g_0(c'+c)a_0$，有 $r_h=1$，另两个 $r_k$ 之和至少为 1。

* 两个 $k=h$ 的三元组中 $w_i\le1/2$，故 $b_i\le z_{\alpha_0/2}$。此时 (1) 给出的增加量至少为 $g_0\eta c x/S$，其中
$$
 \eta=\exp\left(-\frac{(z_{\alpha_0/2}+ca_0)^2}{2S^2}\right)>0.718 .
$$
这是在整个积分段上用 $H'=g$ 的下界。
* 其余四个三元组中，每个增加量至少为 $-g_0 c'(1-r_k)x/S$。确实 (1) 右侧是 $(b_i-c'x)/S$ 和 $(b_i+cx)/S$ 按 $1-r_k,r_k$ 的凸组合，$H$ 在非负半轴递增且凹，斜率不超过 $g_0$。每个轻项作 $k$ 恰两次，合计损失至多 $2g_0 c' x/S$。

在六项中每个间隔作 $B$ 两次。函数 $\cot(B/2)$ 对 $B$ 凸。在三个间隔和为 $\pi$ 的约束下，它们的函数值之和至多
$$
 D=\cot27^\circ+\sqrt3+\cot33^\circ,
$$
因为可行多边形的顶点是 $(54^\circ,60^\circ,66^\circ)$ 的各排列。用 $H(E)\le g_0 E$，再以 $\int_0^a\phi(x)\,dx=p/2$ 和该段的加权均值不超过 $a/2$ 积分，得到
$$
 \frac{\Pr(\mathcal A)}p\ge\sum_i H(b_i/S)-B_* a,\qquad
 B_*=\frac{g_0}2\left(D+\frac{c'-c\eta}{S}\right). \tag{2}
$$

## 3　把权重和水平都推到端点

令 $f(v)=H(H^{-1}(v)/S)$，在 $[0,1]$ 连续延拓。对 $0<v<1$，
$$
 f'(v)=\frac1S\exp\left(-\tfrac12(S^{-2}-1)H^{-1}(v)^2\right).
$$
所以 $f$ 递增且凹。由 $H(b_i/S)=f(p+\alpha w_i)$，对权重作凹函数最小化时可取多边形顶点。约束 $w_i\le1-w_0$、$w_i\ge0$、总和为 1 的顶点是 $(1-w_0,w_0,0)$ 的各排列。因此 (2) 减 1 后至少为
$$
 f(1-\alpha w_0)+f(1-\alpha(1-w_0))+f(p)-1-B_*a . \tag{3}
$$
各个 $f$ 的自变量是 $p=H(a)$ 的非负斜率仿射函数，故 (3) 对 $a$ 也是凹函数。只需在 $0,a_0$ 核验，两个值均大于 $0.001$。这里 $a=0$ 只代入连续表达式 (3)，没有在该点除以 $p$。从而 $\Pr(\mathcal A)-p>0.001p\ge0.001p\tau$。

至此两类权重都已处理，与 [550](550-angle-sign.md) 合起来得到第 548 篇式 (1)。
