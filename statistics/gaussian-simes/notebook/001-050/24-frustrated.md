# 24　允许任意相关符号，每对绝对相关有固定正下界

2026-12-13。待独立复核的证明草稿，依赖 [23](23-positive.md)。本篇主要目的是消除同时定向假设。尚未声称文献新颖性。

**命题。** 固定 $0<c<1$，对任意有限个标准高斯线性投影 $Z_i=u_i^\top Y$，若每对 $|\rho_{ij}|=|u_i^\top u_j|\ge c$，则存在仅依赖 $c$ 的 $\alpha_0(c)>0$ 使
$$
F=P\{\exists S\ne\varnothing:\ \forall i\in S,\ |Z_i|\ge z_{\alpha w(S)}\}\le\alpha
\qquad(0<\alpha\le\alpha_0(c)).
$$
$G=2\overline\Phi,\ z_p=G^{-1}(p),\ a=z_\alpha$。质量 $w_i>0$ 合计 1，$w(S)$ 为组内质量。权重一致时为双侧 Simes 原题。允许任意相关符号、奇异性、重复与任意维数。若并非所有直线重合，结论严格。本文仍只处理充分小的水平，有正下界的限制不能直接取极限去掉。

## 1　每项使用自己的定向

固定一次双侧观测，记所有成功集合的并为 $S$，它仍成功。未拒绝时取空。令 $q=w(S)$。当 $q>0$ 时，$z=z_{\alpha q}$。零投影的零概率情形可忽略。

对每个 $i$ 单独操作。将 $Y$ 乘以 $\operatorname{sign}(Z_i)$，将各 $u_j$ 乘以 $\operatorname{sign}(\rho_{ij})$，得到
$$
x=|Z_i|,\quad W=\operatorname{sign}(Z_i)(Y-u_i Z_i),\quad
Z_j^{(i)}(x)=r_j x+V_j,\quad
r_j=|\rho_{ij}|,\quad V_j=\operatorname{sign}(\rho_{ij})u_j^\top W .
$$
$W$ 仍服从 $u_i^\perp$ 上的标准高斯分布，独立于密度为 $2\phi(x)$ 的 $x>0$，因条件残差独立且中心对称。$V_j$ 的方差记为 $\sigma_j^2=1-r_j^2$。对这些值执行全正规则。定义 $X=X(W)$ 为 $i$ 首次入选的 $x$，$Q_i(x)$ 为 $i$ 入选时全正最大集合的质量，未入选时记零。设
$$
p=G(X)/\alpha,\qquad
\delta(W)=1-\int_X^\infty\frac{2\phi(x)}{\alpha Q_i(x)}dx,\qquad D_i=E\delta(W).
$$
由于 $r_j\ge c$，23 第 1、2 节的所有单坐标结论适用。那些结论对固定 $i$ 只用了 $i$ 与其余各项的相关，未要求其余各项之间的内积为正。

令 $f_i=w_i/Q_i(x)$ 若 $i$ 入选，否则为零。则 $E f_i=\alpha w_i(1-D_i)$。所有局部成功子集都是双侧成功子集，所以都包含在 $S$ 中，且 $Q_i\le q$。于是
$$
\mathbf1_{\{q>0\}}\le\sum_i f_i+
\sum_i\frac{w_i}q\mathbf1_{\{i\in S,\ x<X\}} . \tag{1}
$$
最后一项未拒绝时按零计。式 (1) 对 $S$ 中每个 $i$ 的目标份额 $w_i/q$ 分别比较。局部份额合计可以超过 1，这不会破坏上界。这里没有把不同定向下的局部集合视为同一集合。

当所有直线重合时结论直接成立。以下至少有两条不同直线，所以由 23 式 (2)，每个 $D_i>0$。对固定 $i$，式 (1) 末项去掉 $w_i$，再取条件期望除以 $\alpha$，得到
$$
C(W)=\frac2\alpha\int_{\{x:\ i\in S,\ x<X\}}\frac{\phi(x)}q\,dx .
$$
只需一致地证明 $E C=o(D_i)$。以下写 $D=D_i$。对上述积分中的每个 $x$，将 $S$ 按 $Z_j^{(i)}(x)$ 正负分成两部分，质量记为 $q_+,q_-$。总有 $q_+>0,\ z\le x<X$。

**当 $q_+\ge q/2$。** 直接用 23 第 3–6 节。具体而言，23 式 (9) 只依赖 $z\le x<X$ 和正成员在提高 $x$ 后能够单独越线，完全不需要排除其他集合的成功。本篇的被积权 $1/q$ 还小于或等于 $1/q_+$。23 之后所有条件积分界、残差带比较与高斯反射也只用这些斜率及单坐标结论。因此这部分期望为 $o(D)$。

以下处理 $q_->q/2$，这是允许不同定向的关键。此时至少 $q/2$ 的质量满足
$$
-V_j\ge z+r_j x\ge(1+c)z . \tag{2}
$$

## 2　按门槛分段

取 $s_k=\sqrt{a^2+k}$，$k=0,1,\ldots$，在第 $k$ 段写 $s=s_k,\ t=s_{k+1}$，即 $s\le z<t$。令 $H_s$ 表示此段存在满足 $i\in S,\ x<X,\ q_->q/2$ 的见证 $x$ 的 $W$ 集合。所有集合均可测，例如给定有限的 $S$ 和符号后，$x$ 和 $W$ 的条件可用有限个线性不等式及其逻辑组合给出，再消去 $x$。该段对 $C(W)$ 的贡献至多
$$
\mathbf1_{H_s}\,\frac{2}{G(t)}\int_s^\infty\phi(x)dx
=\mathbf1_{H_s}\frac{G(s)}{G(t)}\le C_0\mathbf1_{H_s},
$$
最后一步用 $\mathcal R(x)\le x+1/x$ 及 $t^2-s^2=1$。因此需要证明 $\sum_k P(H_{s_k})=o(D)$。每个 $H_s$ 满足三个必要条件。

1. $X>s$。
2. 若写 $q_t=G(t)/\alpha$，则
$$
\sum_jw_j\mathbf1_{\{-V_j\ge(1+c)s\}}\ge q_t/2 . \tag{3}
$$
3. 记 $R_s=z_{\alpha q_t/2}=z_{G(t)/2}$，则对任意 $W\in H_s$，
$$
\|W'-(-W)\|<cs\quad\Longrightarrow\quad X(W')\le R_s . \tag{4}
$$
事实上 (2) 涉及的成员在 $-W$ 处的残差至少为 $(1+c)s$。扰动后仍至少为 $s$。当纵坐标为 $R_s$，每个相应值至少 $s+cR_s\ge R_s$，对充分大的 $a$ 成立，因为
$$
s\le R_s\le t+(\log2)/t\le s+2/s .
$$
把这些成员与 $i$ 放在一起，质量至少 $q_t/2$，全部通过 $R_s$，故 $i$ 已入选。这就证明 (4)。注意反射以后所用的 $X$ 仍是**同一个**局部全正规则的函数。

由 (3) 和 Markov 不等式还有一个直接界，取 $\kappa=((1+c/2)^2-1)/2$ 与 23 相同，
$$
P(H_s)\le 2G(t)^{-1}\sum_j w_j\overline\Phi((1+c)s/\sigma_j)
\le C_c e^{-\kappa s^2}. \tag{5}
$$
$\sigma_j=0$ 的项取零。因 $G(t)^{-1}\le C s e^{s^2/2}$，最后一步由正态尾界成立。和 23 第 4 节一样，选 $0<\sigma_0<1$ 使 $\kappa/(2\sigma_0^2)>1/c^2$。若只对 $\sigma_j<\sigma_0$ 的项要求 (3) 的左端至少为 $q_t/4$，相应概率对所有 $k$ 求和为 $o(D)$。详细地，每项乘 $4/G(t)$ 后的上界为
$$
C_c w_j\sigma_j e^{-\kappa s^2/\sigma_j^2}
\le C_c w_j\sigma_j^2 e^{-\kappa s^2/(2\sigma_0^2)}.
$$
这里先用 $\overline\Phi(v)\le\phi(v)/v$，再用一半指数吸收 $1/\sigma_j$。由于 $s_k^2=a^2+k$，级数为几何级数。由 23 式 (2) 即可。

## 3　低于入选位置中位数的段

设 $b$ 是 $X$ 的中位数，$h=1/\sqrt b$。先处理 $s\le b-h$。此时 $R_s<b$ 且 $b-R_s\ge(b-s)/2$，对充分大的 $a$ 一致成立。可分 $s<b/2$ 及 $s\ge b/2$，分别使用 $R_s-s\le2/s$。于是 $P(X\le R_s)\le1/2$。由 (4) 和高斯等周不等式，$-H_s$ 的 $cs$ 邻域包含在 $\{X\le R_s\}$ 中，故
$$
P(H_s)\le e^{-c^2s^2/2}P(X\le R_s)
\le C_c e^{-c^2s^2/2}\frac{D}{b-s}. \tag{6}
$$
第一步将概率写成 $\overline\Phi(v)$，$v\ge0$，再用 $\overline\Phi(v+cs)\le e^{-c^2s^2/2}\overline\Phi(v)$。第二步用 23 式 (6)。当 $s<b/2$，分母至少为 $b/2$，几何级数求和即为 $o(D)$。当 $b/2\le s\le b-h$，分母至少为 $h$，而指数级数的首项至多 $e^{-c^2b^2/8}$，求和仍为 $o(D)$。

## 4　中位数附近与以上的段

若 $D\ge e^{-\nu b^2}$，$\nu=\kappa/8$，对 $s>b-h$ 直接用 (5) 求和，结果为 $o(D)$。以下设 $D<e^{-\nu b^2}$。

**高段 $s\ge b+h$。** 函数 $X$ 在正交补上为 $1/c$-Lipschitz，因为改变 $W$ 的影响可由把纵坐标提高 $\|\Delta W\|/c$ 抵消，交换两点亦然。令 $p_H=P(X>b+h)$。由 23 式 (7) 有 $p_H\le C_c D/\sqrt b$。若 $p_H=0$，这些段全为空事件或零概率事件。否则令 $v=\Phi^{-1}(1-p_H)$，由 $D<e^{-\nu b^2}$ 和正态尾下界，有 $v\ge k_c b$。再用高斯等周不等式，$u=s-b-h\ge0$ 时
$$
P(H_s)\le P(X>s)\le\overline\Phi(v+cu)
\le p_H e^{-cvu-c^2u^2/2}
\le p_H\exp[-k'_c(s^2-(b+h)^2)].
$$
最后一步取充分小的固定 $k'_c>0$。高段求和至多 $C_c p_H=o(D)$。

**中段 $|s-b|<h$。** 共有至多 $4\sqrt b+2$ 段。第 2 节末尾已控制 $\sigma_j<\sigma_0$ 的贡献。对其余项沿用 23 第 5 节的 $p_*,t_j,a_j$，即
$$
p_*=G(b)/\alpha,\qquad t_j=(1-r_j)b-4h,\qquad a_j=w_j/p_* .
$$
注意 $t_j$ 是各残差的门槛，与 $t=s_{k+1}$ 含义不同。此时 $(1+c)s\ge t_j+cb$，且 $q_t/p_*\ge e^{-C\sqrt b}$。若 (3) 中 $\sigma_j\ge\sigma_0$ 的项合计至少为 $q_t/4$，则
$$
\min\left(1,\sum_{\sigma_j\ge\sigma_0} a_j
\mathbf1_{\{-V_j\ge t_j+c b\}}\right)\ge\tfrac14 e^{-C\sqrt b}.
$$
由中心对称、23 式 (16) 和该式前的窄带估计，此事件概率至多
$$
C_c b\,e^{-\lambda b^2+C_c\sqrt b}D .
$$
对全部中段求和仍为 $o(D)$。至此 $\sum_k P(H_{s_k})=o(D)$ 得证。

## 5　结论与限制

由各项在自身定向下的估计和 (1)，
$$
F\le \alpha-\alpha\sum_iw_iD_i
+\alpha\sum_iw_i\,o(D_i).
$$
每个小量只需 $a$ 足够大，与模型及 $i$ 一致。故在至少两条直线不同的情形，$F<\alpha$。推导没有要求不同定向下的条件残差相互独立。

这是一个量词上强于逐个固定模型取小水平的结论。若同时让最小绝对相关趋零，推导中的高斯邻域半径、分段概率指数和单坐标余量均需重新估计。本篇未证明 $c=0$ 的情形，也没有给出一般水平的论证。
