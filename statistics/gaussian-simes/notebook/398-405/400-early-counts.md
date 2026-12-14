# 400　若拒绝概率逼近上限，较早的计数必须集中

2026-12-14。局部解析证明草稿，待独立复核。接 [399](399-subset-gain.md)。本篇的计数是原始 p 值越过门槛的加权总数乘上 $e^t$，不使用额外噪声。

## 1　必要条件

考虑任意序列，满足第 399 篇的条件 (1)，$h$ 取固定区间 $[h_-,h_+]\subset(1,\infty)$ 中的值，且
$$
 h F_R(1/h)\longrightarrow 1 .\tag{1}
$$
由于 [394](../390-397/394-uniform-ratio.md) 的上界，若在所述范围内每个系统都是反例，必然有 (1)。设 $s\to\infty,\ s\le T=\log m$，取任意固定 $0<\theta<1$ 和在 $(s,K)$ 下可保留的权重 $\lambda$，$K$ 固定，定义
$$
 H_t^\lambda=\sum_i\lambda_i e^t\mathbf1_{\{|Z_i|\ge z(t)\}},\qquad
 \beta=\sum_i\lambda_i .
$$
则
$$
 \boxed{\quad
 \sup_{0\le t\le\theta s}\mathbb E|H_t^\lambda-\beta|\to0,\qquad
 \sup_{0\le t\le\theta s} H_t^\lambda-\beta\to0\quad\text{依概率}.
 \quad}\tag{2}
$$
允许 $s$ 和权重随系统变化。第二式只控制向上的最大偏差。第一式中的上确界在期望以外。

## 2　非负凸函数的一个事实

若非负连续凸函数 $C$ 作用于维数可变的标准高斯，且对固定 $H>0$ 有 $\mathbb E(C-H)_+\to0$，则
$$
 \mathbb E|C-\mathbb E C|\to0 .\tag{3}
$$
令 $D=\min(C,H)$，则只需说明 $\operatorname{Var}D\to0$。若沿子列方差不小于 $v>0$，取固定 $0<\eta<\min(1/4,v/(4H^2))$。以 $x,y$ 为 $D$ 的 $\eta,1-\eta$ 左分位数，必有 $(y-x)^2\ge v-2\eta H^2$，因为方差不超过 $\mathbb E(D-x)^2$。令 $z=(x+y)/2$，则 $x<z<H$，$\Pr(C\le x)\ge\eta$，$\Pr(C\le z)\le1-\eta$。

由 [Ehrhard–Borell 不等式](https://arxiv.org/pdf/1709.00061#page=2)，$u\mapsto\Phi^{-1}\Pr(C\le u)$ 在 $[x,H+1]$ 上凹。这里 $C$ 非常数，沿某条射线无界，故在该区间变换有限。从 $x,z$ 两点向右外推，$\Phi^{-1}\Pr(C\le H+1)$ 有仅依赖 $H,v,\eta$ 的上界。这与 $\Pr(C>H+1)\to0$ 矛盾。由此得到 (3)。

## 3　从一档集中到此前所有档的最大值

取 $\theta<\theta'<1$，在 399 中选共同网格。取最后一个不超过 $\theta's$ 的网格点 $t_*$。由第 399 篇第 2 节及 (1)，必有
$\mathbb E(C_{t_*}^\lambda-h_+)_+\to0$，否则在某子列上得到固定严格余量。由 (3)、$\mathbb E B_{t_*}^\lambda=\beta$ 及延长误差，
$$
 \mathbb E|B_{t_*}^\lambda-\beta|\to0 .
$$
固定 $\varepsilon>0$，在所有 $t_j\le t_*$ 上检查 $C_{t_j}^\lambda\ge\beta+\varepsilon$。本段的停止只用这部分得分。令 $A$ 为曾经满足的事件。按 [393 第 4 节](../390-397/393-moving-noise.md) 的记账，首次过线时把离开区域上的 $B^\lambda$ 积分记下，其余区域继续比较到 $t_*$。于是
$$
 \beta\ge(\beta+\varepsilon-d^3)\Pr(A)
 +\mathbb E[\mathbf1_{A^c}B_{t_*}^\lambda]-O_\varepsilon(d).
$$
确实，延长误差在 $\sup_t H_t^\lambda\le1/d$ 时不超过 $d^3$，例外概率由 [306 式 (4)](../305-309/306-smoothed-maximal.md) 至多为 $ed$。代入末点集中得到 $\Pr(A)\to0$。由 399 第 1 节在相同网格上对部分权重的比较，$\sup_{t\le\theta s}H_t^\lambda\le e^{4d}(\beta+\varepsilon)+4dh$ 除去概率趋零的事件。又 $H_0^\lambda=\beta$，故 (2) 第二式成立。

由于 $\mathbb E H_t^\lambda=\beta\le1$，
$$
 \mathbb E|H_t^\lambda-\beta|=2\mathbb E(\beta-H_t^\lambda)_+
 =2\mathbb E(H_t^\lambda-\beta)_+ .
$$
仅由依概率的上界不能推出最后一个期望趋零。下面控制极少数样本上可能出现的大计数。

## 4　用较晚的得分控制尾部积分

先证对任意中心对称开凸集 $D$ 及任意 $0\le t\le\theta s$，一致有
$$
 \mathbb E[\mathbf1_{D^c}H_t^\lambda]\le
 \mathbb E[\mathbf1_{D^c}B_{t_*}^\lambda]+o(1).\tag{4}
$$
给定 $Z_i=x$ 时 $D^c$ 的概率是 $|x|$ 的非减函数。取 $\theta<\theta_1<\theta_2<\theta'$。第 399 篇的 $u(t_*,v)$ 在 $\nu$ 概率趋于 1 的一批 $v$ 上至少是 $\theta_2 s$。确实只需 $dv\le t_*-\theta_2 s$。又 $L=1000\log(1/d)=O(\log s)$，故 $b_{t_*}\to1$。令 $X_i=b_{t_*}Z_i+\sqrt{1-b_{t_*}^2}N_i$，则
$$
 \Pr(|Z_i|\ge z(\theta_1 s)\mid |X_i|\ge z(\theta_2 s))\to1,\qquad
 \Pr(|Z_i|> z(\theta_1 s)\mid |Z_i|\ge z(t))\le e^{-(\theta_1-\theta)s}.
$$
第一式由条件正态分布和 $b_{t_*}z(\theta_2 s)-z(\theta_1 s)\to\infty$ 得到，给定更大的 $|X_i|$ 下界仍成立。两种条件下给定 $Z_i$ 后的正交补分布相同。把 $\Pr(D^c\mid Z_i=z(\theta_1s))$ 作为中间值比较，对 $i$ 和 $v$ 平均即得 (4)。误差不依赖 $D$。

当 $t\ge1$ 时，用 [306 第 3 节](../305-309/306-smoothed-maximal.md) 的函数
$$
 S_{t-1}=e^{t-1}\sum_i\lambda_i\,(-\log G(|Z_i|)-t+1)_+ .
$$
它是非负偶凸函数，均值 $\beta$，且 $H_t^\lambda\le e S_{t-1}$。对任意 $A>e$，取 $D=\{S_{t-1}<A/e\}$，用 (4) 和末点的平均绝对误差趋零得
$$
 \mathbb E[H_t^\lambda\mathbf1_{\{H_t^\lambda\ge A\}}]
 \le \beta\Pr(D^c)+o(1)\le e/A+o(1).
$$
$t<1$ 时计数本身不超过 $e$。将正偏差截在固定 $A$ 处，使用第 3 节的依概率上界，再让 $A\to\infty$，即得 (2) 第一式。这里较晚门槛与较早门槛之间保留了固定的比例间隔。
