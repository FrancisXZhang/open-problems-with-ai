# 395　从相对误差到固定的严格余量

2026-12-14。局部解析证明草稿，待独立复核。使用 [394](394-uniform-ratio.md) 中的结论和记号。这里把一次较早的波动保留到最后。仅有第 394 篇的条件时，以下严格余量可能不存在。

## 1　命题

对一列 $m\to\infty$ 的等权检验，令 $T=\log m$。仍假设 $\log M=o(T)$。另设有尺度 $n\to\infty$，使得对固定 $C_0,c_0>0$ 有
$$
 \boxed{\quad
 \frac1{m^2}\sum_{i,j}e^{n r_{ij}}\le C_0,\qquad
 n^2 v\ge c_0,\qquad v=\frac1{m^2}\sum_{i,j} r_{ij}^2 .
 \quad}\tag{1}
$$
计入对角，因此 $n\le T+\log C_0$。对每个固定 $1<h_-<h_+<\infty$，有一个仅依赖 $C_0,c_0,h_-,h_+$ 的常数 $c_*>0$，使充分靠后的系统满足
$$
 \sup_{h_-\le h\le h_+} h F_R(1/h)\le 1-c_* .\tag{2}
$$
起始位置可以依赖序列。本篇无须对每一个更大倍数的 $n$ 控制指数矩。

## 2　保留每一次更新的差

用 [394 第 2 节](394-uniform-ratio.md) 的 $B=T+\log h$，把 $d$ 取为 $\max(2D,n^{-1/8})$。仍有 [392 式 (1)](392-rotation.md)，$d\to0$ 且 $L=1000\log(1/d)=O(\log n)$。使用 [393](393-moving-noise.md) 的网格 $t_j$、门槛 $l=(1-10d)h$，起始区域为全空间。令 $E_j$ 表示截至 $t_j$ 已经有一次 $C_{t_i}\ge l$，$\mu_j=\Pr(E_j)$，剩余区域 $D_j=E_j^c$。

在未离开区域把 $B_{t_j}$ 换成 $B_{t_{j+1}}$ 时，减掉的积分为
$$
 J_j=\mathbb E[\mathbf1_{E_j}(B_{t_{j+1}}-B_{t_j})]\ge0 .
$$
因为每个得分均值为 1，且有 393 式 (2)。对每个前缀，把所有已离开的样本分别按首次离开的得分计入，再保留各项 $J$，与 393 第 4 节相同，得到
$$
 \mathbb E[\mathbf1_{E_j}B_{t_j}]\ge(1-11d)h\mu_j-ed,\qquad
 h F_R(1/h)\le1-\sum_j J_j+O(d) .\tag{3}
$$
第一式还给出 $1-\mu_j\ge p_0>0$，$p_0$ 只依赖 $h_-$。下文在 $a=n/10^5$ 至 $2a$ 之间取得固定余量。

## 3　先有固定正概率过线

取首个 $t_j\ge a$，写 $t=t_j$，$a\le t\le a+d$，有 $b_t^2\ge1/2$。令
$$
 P=\frac1m\sum_i a_i a_i^\top,\qquad
 X=\frac{Y^\top P Y-\operatorname{tr}P}{\sqrt{2v}} .
$$
$\operatorname{tr}(P^2)=v$，$\mathbb E X=0$，$\mathbb E X^2=1$，$\mathbb E X^4\le15$，见 [339 第 3 节](../331-339/339-two-averages.md)。对每个 $s\in[t/2,t]$，给定 $b_t Z_i+\sqrt{1-b_t^2}N$ 后取二次型的条件均值并积分，得
$$
 \mathbb E[(P_{b_t}H_s) X]
 =b_t^2 z(s)R(z(s))\sqrt{v/2}\ge c_1>0 .
$$
最后一步用 $z(s)^2\ge s$ 与 (1)。此外 $\mathbb E H_s^2\le C$。确实当 $r\le1/2$ 时，由 [332 式 (4)](../331-339/332-smoothed-count.md)，二元核至多 $1+C(1+s)^2r^2 e^{2sr}\le C'e^{nr}$。当 $r>1/2$ 时直接用 $e^{2s}\le e^{nr}$。因此 $\mathbb E[B_t X]\ge c_1$，$\|B_t\|_2\le C$。

于是存在固定 $\mu_*>0$ 使 $\Pr(C_t>h_+)\ge\mu_*$。为说明此步，若沿子列该概率趋于零，则对 $D'=\min(C_t,h_+)$ 有 $\mathbb E[D'X]\ge c_1-o(1)$。事实上
$$
 \mathbb E[|D'-B_t|\,|X|]\le
 \|B_t\|_2\|X\|_4\Pr(C_t>h_+)^{1/4}
 +\sqrt{h_+\mathbb E(C_t-B_t)} .
$$
第 393 篇第 3 节的单项积分直接给 $\mathbb E(C_t-B_t)\le d^4$，无需对该篇的 $M$ 取期望。故 $\operatorname{Var}D'\ge c_1^2/4$。取足够小的固定 $\eta\in(0,1/8)$，$D'$ 的 $\eta,1-\eta$ 左分位数 $x,y$ 的差有固定正下界，因为方差至多 $(y-x)^2+2\eta h_+^2$。取中点 $z=(x+y)/2<h_+$。有 $\Pr(C_t\le x)\ge\eta,\ \Pr(C_t\le z)\le1-\eta$。由 [Ehrhard–Borell 不等式，Shenfeld 与 van Handel 定理 1.1](https://arxiv.org/pdf/1709.00061#page=2)，对连续凸函数 $C_t$，$\Phi^{-1}(\Pr(C_t\le u))$ 在 $[x,h_+]$ 上凹，因下水平集的凸组合包含于相应中间下水平集。分位数变换在此有限，因为 $C_t$ 沿任一检验方向无界。利用 $x,z$ 两点将上界外推到 $h_+$，得固定有限上界，矛盾。这些常数都可按 (1) 和水平区间选取。

以后只取 $a\le t_j<t_{j+1}\le2a$。有 $\mu_j\ge\mu_*$，由 (3)
$$
 \mathbb E[\mathbf1_{E_j}B_{t_j}]-\mu_j\ge c_2>0 .\tag{4}
$$

## 4　排除大量饱和截面

对每一段固定 $b=b_{t_j}$ 和 $D=D_j$。设 $X_i=b Z_i+\sqrt{1-b^2}N_i$，$N_i$ 为新增独立标准高斯。记
$$
 q_i(x)=\Pr(D^c\mid X_i=x),\qquad
 p_i(s)=\Pr(D^c\mid |X_i|\ge z(s)) .
$$
本节 $p_i(s)$ 是条件概率。给定任何固定 $\varepsilon>0$，有固定 $\eta_0>0$，使对 $0\le x\le2\sqrt a$
$$
 \frac1m\#\{i:1-q_i(x)<\eta_0\}<\varepsilon .\tag{5}
$$
这是 [385 第 2、3 节](../383-389/385-group-slices.md) 的固定常数版本。若下标集 $I$ 的比例至少为 $\varepsilon$，令 $V_i=X_i/2+\sqrt3 N'_i/2$，$N'_i$ 独立标准高斯。函数
$$
 f(z)=m^{-1}\sum_{i\in I}\Pr(D\mid V_i=z\sqrt a)
$$
在 0 处至少为 $\varepsilon p_0$，在 $[6,7]$ 上至多为 $\eta_0+e^{-a/2}$。按 385 的密度比延拓，$|z|\le32$ 时模至多为 $\sqrt{2C_0}$，因为 $342a\le n$。在 $[6,7]$ 用 $k+1$ 个等距点插值回 0，得到
$$
 \varepsilon p_0\le (14e)^k(\eta_0+e^{-a/2})+\sqrt{2C_0}(7/25)^{k+1}.
$$
先取固定 $k$ 够大，再取固定 $\eta_0$ 够小，最后让 $n$ 充分大，即得矛盾。式 (5) 对每个 $x$ 分别成立。

## 5　积分到下一次更新

$p_i$ 单调不减，$p_i'(s)=p_i(s)-q_i(z(s))$。若 $1-q_i(z(s))\ge\eta_0$ 且 $a/2\le s\le2a$，则
$$
 p_i'(s)\ge \frac{c\eta_0}{a}\,(p_i(s)-\mu_j).
$$
确实，$1-q_i$ 偶且对数凹。由 $z(s+1)/z(s)\ge1+c'/a$，在 $0,z(s),z(s+1)$ 上外推，得
$q_i(z(s+1))-q_i(z(s))\ge(c''\eta_0/a)(q_i(z(s))-q_i(0))$。将 $p_i(s)$ 写成 $q_i(z(s+u))$ 对单位指数 $u$ 的平均，只取 $u\ge1$ 的增量，代入 $q_i(z(s))=p_i(s)-p_i'(s)$ 和 $q_i(0)\le\mu_j$ 即可。对其余下标只用 $p_i'\ge0$。

令 $d\nu(u)=(1-d)e^{-(1-d)u}du$。对每个 $u$，时间从 $t_j$ 走到 $t_{j+1}$ 时，$s(t,u)$ 至少增加 $(t_{j+1}-t_j)/2$。先保持 $b$ 不变，在每个 $u$ 只用开头这一长度的增量，再增大 $b$，后一步由 393 式 (2) 对 $J_j$ 的贡献非负。对 $0\le v'\le(t_{j+1}-t_j)/2$，取 $s=s(t_j,u)+v'$。用 (5) 取 $\varepsilon<c_2/2$，得
$$
 \begin{aligned}
 \int\frac1m\sum_i p_i'(s)\,d\nu(u)
 &\ge\frac{c\eta_0}{a}
 \left[\int\frac1m\sum_i p_i(s(t_j,u))\,d\nu(u)-\mu_j-\varepsilon\right]\\
 &\ge c_3/a ,
 \end{aligned}
$$
最后用 (4)。积分给 $J_j\ge c_3(t_{j+1}-t_j)/(2a)$。所取网格区间总长至少 $a-2d$，故 $\sum J_j$ 有固定正下界。(3) 给出 (2)。
