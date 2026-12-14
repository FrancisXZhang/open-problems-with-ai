# 403　原始越界与凸集越界在前段的双向比较

2026-12-14。解析证明草稿，待独立复核。接 [392](../390-397/392-rotation.md)、[393](../390-397/393-moving-noise.md)。本篇第 1 至 3 节不要求误报率接近上限。

## 1　两个事件

令 $T=\log m\to\infty$，满足第 [399 篇](399-subset-gain.md) 的 $\log M=o(T)$，且 $1<h_-\le h\le h_+<\infty$。用第 399 篇的参数与网格，但本篇只需对全体原权重 $1/m$ 使用 392 式 (2)。取任意前缀末端 $t_j$，令
$$
 X_j=\max_{k\le j} C_{t_k},\quad
 E_j=\{X_j\ge l\},\quad D_j=E_j^c,\quad
 A_j=\{\exists\,0\le t\le t_j:H_t\ge h\},\quad l=(1-10d)h .
$$
则一致有
$$
 \boxed{\quad\Pr(A_j\mathbin{\triangle} E_j)=O(d).\quad}\tag{1}
$$
这里对称差包括两个方向的误判，常数可依赖 $h_-,h_+$。一边由 392 式 (2) 得到，$\Pr(A_j\setminus E_j)=O(d)$。下面补另一边。

## 2　一次平滑只从更晚门槛取极少的质量

记 $\mathcal M=\sup_{y\ge0}H_y$。对网格点 $v$，
$$
 C_v\le \sup_{0\le t\le v} H_t + 2d^4\mathcal M .\tag{2}
$$
若 $b_v=0$，直接用 $C_v=H_0=1$。否则固定 $b=b_v,\ u\in[v/2,v]$，考虑非减函数
$$
 g(x)=e^u\Pr(|bx+\sqrt{1-b^2}N|\ge z(u)),\quad x\ge0 .
$$
由于 $\mathbb E g(|N|)=1$，把质量 $g(0)$ 放在 0，将 $G(x)\,dg(x)$ 经 $t=-\log G(x)$ 推前即得一个概率测度 $\pi$。按层集积分 $P_bH_u=\int H_t\,d\pi(t)$。端点不影响非零处的积分。

取相关为 $b$ 的两个标准正态 $N_1,N_2$，则
$$
 \begin{aligned}
 \pi((v,\infty))&\le \mathbb E[g(|N_1|)\mathbf1_{\{|N_1|\ge z(u)\}}]\\
 &= e^u\Pr(|N_1|,|N_2|\ge z(u))\\
 &\le 2\frac{G(z(u)\sqrt{2/(1+b)})}{G(z(u))}
 \le 2\exp\left(-\frac{(1-b)z(u)^2}{2(1+b)}\right).
 \end{aligned}
$$
倒数第二步使用两个正态变量的和或差，最后用 $-(\log G)'(x)\ge x$。按 393 第 3 节，$(1-b^2)z(u)^2\ge L/8$，$L=1000\log(1/d)$。于是上界至多 $2e^{-L/64}\le d^4$。在 $u$ 上按 399 第 1 节的权重平均，再用 393 式 (4) 控制 $C_v-B_v$，即得 (2)。故在 $\mathcal M\le1/d$ 时，$X_j\ge h+d$ 蕴含 $A_j$。例外概率至多 $ed$。

## 3　凸得分落在窄区间内的概率

取 $a=(1+h_-)/2$。在同一网格的前缀用固定门槛 $a$ 检查，仍可用 393 第 4 节的首次过线记账及 (4) 的延长界，得到
$$
 (a-d^3)\big(\Pr(X_j\ge a)-ed\big)\le1 .
$$
因此 $\Pr(X_j<a)\ge p_0>0$，均匀适用于所有前缀。$X_j$ 是连续凸函数。若前缀中所有 $b_v=0$，则 $X_j=1$。其余情形 $X_j$ 沿某条射线无界，根据 [Ehrhard–Borell 不等式](https://arxiv.org/pdf/1709.00061#page=2)，函数 $q(x)=\Phi^{-1}\Pr(X_j\le x)$ 在 $[a,\infty)$ 上有限且凹。

取 $x=l-d,\ y=h+d$。充分小的 $d$ 下 $x-a\ge(h_--1)/4$，且
$$
 \Pr(l\le X_j<h+d)
 \le \Phi(q(y))-\Phi(q(x))
 \le \frac{y-x}{x-a}\,(q(x)-q(a))\sup_{u\ge q(x)}\phi(u)
 \le C d .
$$
最后用 $q(x)\ge q(a)\ge\Phi^{-1}(p_0)$，以及 $(v-\Phi^{-1}(p_0))\sup_{u\ge v}\phi(u)$ 在 $v\ge\Phi^{-1}(p_0)$ 上有界。与 (2) 合并得 (1)。不需要事先假设最大值无原子。

## 4　逼近上限时每个前缀都保留等式

另设 $hF_R(1/h)\to1$。则对所有前缀一致有
$$
 \boxed{\quad h\Pr(E_j)+\mathbb E[\mathbf1_{D_j}B_{t_j}]=1+o(1).\quad}\tag{3}
$$
上界为 393 第 4 节的首次过线比较，只检查到 $t_j$，不更换末点得分。下界从 $D_j$ 继续，除去概率 $O(d)$ 的事件，在 $D_j$ 中若全程过线，则以后有一次凸得分达到 $l$ 或在全部检查后剩余的区域上末段原计数达到 $h$。对从 $t_j$ 开始的检查使用同一积分比较，起始积分为 $\mathbb E[\mathbf1_{D_j} B_{t_j}]$，其后仍用 393 式 (3) 及 [331](../331-339/331-terminal-window.md) 的末段界。因此
$$
 h F_R(1/h)\le h\Pr(E_j)+
 \mathbb E[\mathbf1_{D_j} B_{t_j}]+O(d).
$$
这给出 (3)。第 404 篇将 (1) 和 (3) 合并，用于原始计数的首次越界概率。
