# 1111　用残差协方差的最大特征值控制罕见的大门槛

2026-12-15。解析证明草稿，待独立复核。沿用 [1109](1109-upper-core.md) 的核心子集 $C$，但**不要求该篇式 (1) 的对数条件**。为了处理 $a$ 任意接近零的情形，以下改进对大门槛事件的概率估计。

## 1　量的定义

按参考符号翻转后 $x=|X|$，各项为 $r_i x+R_i$，其中 $R_i=\langle v_i,W\rangle$，$W$ 是独立于 $x$ 的有限维标准高斯向量。保持 [1108](1108-upper-strips.md) 的 $D\le10^{-6}$，有 $s_i=\|v_i\|\le2D$。定义
$$
   \Lambda=\left\|\sum_iw_i v_i v_i^\top\right\|_{\rm op}
           =\max_{\|\theta\|=1}\sum_iw_i\langle v_i,\theta\rangle^2 .
$$
必要时可添一个未用的高斯坐标。$\Lambda=0$ 恰在所有 $R_i=0$ 时成立。接下来要控制的概率必须与 $\Lambda$ 同时消失，即使残差空间维数很高。

任取一个正交投影 $P$，包括恒等映射。写 $U_i=\langle Pv_i,W\rangle$。令
$$
          f(y)=10^4\,(|y|-0.1)_+^2 e^{16y^2},
             \qquad B_P=\left\{\sum_i w_i f(U_i)\ge1\right\}.
$$
本篇证明
$$
              \boxed{\qquad \Pr(B_P)\le10^{-36}\Lambda .\qquad}       \tag{1}
$$

## 2　为什么可以用这个事件

对于 $u\ge0.15$，有 $f(u)\ge 1/G(3u)$。事实上 $\lambda(x)=g(x)/G(x)$ 满足 $\lambda(0)<1$ 且 $\lambda'(x)<1$，后者由正态截断方差 $1+x\lambda(x)-\lambda(x)^2>0$ 得到。因此
$$
        1/G(3u)\le\exp(3u+9u^2/2)\le\exp(1/2+9u^2).
$$
而 $10^4(0.15-0.1)^2=25$。所以 [1108](1108-upper-strips.md) 的 $E_{0.45}\subset B_I$。

还需要一个在移动某个残差坐标时有效的版本。若 $P=I-\theta\theta^\top$，写 $y=\langle\theta,W\rangle$，则
$$
    Z_i=r_i x+f_i y+U_i,\qquad f_i=\langle v_i,\theta\rangle .
$$
这里 $f_i$ 为标量，与函数 $f$ 分开。$B_P$ 只取决于正交部分，与 $(x,y)$ 独立。当 $x\le0.225,\ |y|\le4$，若有成功集达到门槛 $z\ge0.45$，其中每个成员都必须有
$$
            |U_i|\ge z-0.225-8D\ge z/3\ge0.15 .
$$
同 1108 第 2 节对入选成员求和，这就要求 $B_P$ 发生。因此在 $B_P^c$ 上可同时排除上述矩形内任意 $(x,y)$ 的大门槛成功。

## 3　高斯方差估计

对任意标准差 $s\le 2\cdot10^{-6}$ 的中心正态变量 $U$，
$$
              \mathbb E[f(U)+f'(U)^2]\le10^{-40}.                   \tag{2}
$$
因为 $f$ 连续可微，在 $|y|\le0.1$ 上两项均为零。其余位置可用
$$
       f(y)+f'(y)^2\le 10^{14} e^{34y^2}
$$
直接估计。具体地，令 $x=|y|$，则 $|f'(y)|\le 10^4(2x+32x^3)e^{16x^2}$，平方用 $(b+c)^2\le 2(b^2+c^2)$ 及 $x^{2j}\le j! e^{x^2}$。对 $s>0$，
$$
   \mathbb E[e^{34U^2}\mathbf1_{\{|U|>0.1\}}]
       =\frac{G(0.1\sqrt{1-68s^2}/s)}{\sqrt{1-68s^2}}
       \le 2e^{-1000}.
$$
$s=0$ 直接成立。

令 $H(W)=\sum_iw_i f(U_i)$。取 $W'$ 为独立副本，写 $W_t=W\cos t+W'\sin t$。由微积分基本定理和 Cauchy–Schwarz，
$$
 \begin{aligned}
 2\operatorname{Var}H
   &=\mathbb E\big[(H(W_{\pi/2})-H(W_0))^2\big]\\
   &\le \frac\pi2\int_0^{\pi/2}
             \mathbb E\big[\langle\nabla H(W_t),W'_t\rangle^2\big]\,dt
    =\frac{\pi^2}4\mathbb E\|\nabla H(W)\|^2 .
 \end{aligned}
$$
这里 $W'_t$ 表示对 $t$ 的导数，它与 $W_t$ 相互独立且均为标准正态。对任意单位向量 $v$ 再用 Cauchy–Schwarz，
$$
   \langle v,\nabla H(W)\rangle^2
       \le \sum_iw_i\langle v,Pv_i\rangle^2\ \sum_iw_i f'(U_i)^2
       \le \Lambda\sum_iw_i f'(U_i)^2.
$$
取上确界并使用 (2)，得到 $\operatorname{Var}H\le2\cdot10^{-40}\Lambda$ 且 $\mathbb EH\le10^{-40}$。应用 Chebyshev 不等式得到 (1)。
