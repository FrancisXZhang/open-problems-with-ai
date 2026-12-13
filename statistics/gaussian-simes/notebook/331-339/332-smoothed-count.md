# 332　用相关系数的一个平均值控制平滑误差

2026-12-13。解析草稿，待独立复核。给定 $m$ 个单位方差的联合中心高斯 $Z_i$，相关矩阵可奇异。只观察其中任意子集 $W$，各权重保持为 $1/m$。下文 $T$ 表示 $\log m$，原正态门槛写作 $z(t)=G^{-1}(e^{-t})$，$G=2\bar\Phi$。令
$$
 r_{ij}=|\rho_{ij}|,\quad f(r)=\frac{2r}{1+r},\quad
 A_W=\frac1{m^2}\sum_{i,j\in W}e^{T f(r_{ij})},\qquad
 \omega=|W|/m .
$$
对角项对 $A_W$ 的贡献是 $\omega$。本篇只要求
$$
 A_W\le T^{1/10}. \tag{1}
$$

## 1　两种计数

使用下列参数，幂次未优化。
$$
 \epsilon=T^{-1/200},\quad \lambda=T^{-59/100},\quad b=1-\lambda,\quad
 \sigma^2=1-b^2,\quad U=T^{3/5},\quad
 \Delta=T^{49/50},\quad V=T-\Delta .
$$
对 $t\ge0$，记
$$
 H(t)=\frac{e^t}{m}\sum_{i\in W}\mathbf1_{\{|Z_i|\ge z(t)\}},\qquad
 B(t)=\frac{e^t}{m}\sum_{i\in W}\Pr_N(|b Z_i+\sigma N|\ge z(t)).
$$
每次只对一个独立标准正态 $N$ 积分。两者的期望均为 $\omega$。

对 $[0,U]$ 和 $[U,V]$ 分别取间距至多 $\epsilon$ 的等距网格，包含端点，各用 $\lceil\text{区间长度}/\epsilon\rceil$ 段。对任意 $h\ge1$，除去概率至多 $O(h^{-2}T^{-1/40})$ 的事件，同时有
$$
 |H(t)-\omega|\le\epsilon h\quad(前一网格),\qquad
 |H(t)-B(t)|\le\epsilon h\quad(后一网格). \tag{2}
$$
在任一网格内部，若 $s$ 是 $t$ 左边最近的网格点（允许相等），则 $H(t)\le e^\epsilon H(s)$。因此 (2) 也可用于连续门槛的上界。

## 2　二元正态尾概率

对相关系数 $r\in[0,1]$ 的两个标准正态 $X,Y$，写
$$
 K_t(r)=e^{2t}\Pr(|X|\ge z(t),|Y|\ge z(t)).
$$
取 $x=z(t)$。每个符号组合都可用两项和的单侧尾概率估计，得
$$
 K_t(r)\le4 e^{2t-x^2/(1+r)}
 \le C(1+t)e^{t f(r)} .\tag{3}
$$
这里用 $G(x)\ge c e^{-x^2/2}/(1+x)$ 和 $x^2\le2t$。对 $r\le1/2$，二元密度 $\phi_r$ 满足 $\partial_r\phi_r=\partial_{xy}\phi_r$，直接微分可核对。四个象限分别积分得
$$
 K'_t(r)=2 e^{2t}\{\phi_r(x,x)-\phi_r(x,-x)\},\qquad K'_t(0)=0 .
$$
两个密度分别是 $(2\pi\sqrt{1-r^2})^{-1}\exp(-x^2/(1\pm r))$，在此区间内其对数导数的绝对值至多 $C(1+t)$。因此
$$
 |K''_t(r)|\le C(1+t)^2 e^{t f(r)},\qquad
 |K_t(r)-1|+|(r\partial_r)^2 K_t(r)|
 \le C(1+t)^2 r^2 e^{t f(r)} .\tag{4}
$$
最后一步使用 $K_t(0)=1$ 及 $f$ 不减。

## 3　先后两段方差

$\operatorname{Var}H(t)$ 为 $K_t(r_{ij})-1$ 在 $W$ 内求和后除以 $m^2$。同理
$$
 \mathbb E(H(t)-B(t))^2
 =m^{-2}\sum_{i,j\in W}\{K_t(r_{ij})-2K_t(br_{ij})+K_t(b^2r_{ij})\}. \tag{5}
$$
即使 $i=j$，$B^2$ 展开时也用两份独立的新增噪声。符号因双侧尾而消失。

在 $r\le1/2$ 上，(5) 每项用 $s\mapsto K_t(e^s r)$ 的二阶导数在边长 $-\log b$ 的正方形上积分，以 (4) 得上界
$C\lambda^2(1+t)^2 r^2 e^{tf(r)}$。注意 $f(r)\ge r$，故
$$
 r^2 e^{t f(r)}\le C (T-t)^{-2} e^{T f(r)}\qquad (0\le t<T).
$$
在 $r>1/2$ 上，两段都用 (3)，因 $f(r)\ge2/3$，总计至多 $C(1+T)A_W e^{-2\Delta/3}$。于是
$$
 \sup_{0\le t\le U}\operatorname{Var}H(t)
 \le C(1+U)^2 T^{-2} A_W+O(e^{-\Delta/2})=O(T^{-7/10}),
$$
$$
 \sup_{U\le t\le V}\mathbb E(H(t)-B(t))^2
 \le C\lambda^2 T^2\Delta^{-2} A_W+O(e^{-\Delta/2})
 =O(T^{-26/25}) .
$$
分别乘网格点数 $O(U/\epsilon), O(T/\epsilon)$，再除以 $\epsilon^2 h^2$，两项为 $O(h^{-2}T^{-17/200})$ 和 $O(h^{-2}T^{-1/40})$。这就由 Chebyshev 不等式及并集界得到 (2)。
