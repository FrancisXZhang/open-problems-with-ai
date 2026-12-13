# 176　按残差尺度选取小区间，估计每项检验的拒绝份额

2026-12-13，证明草稿。[177](177-small-anchor.md) 用于小水平。这里的局部规则只纳入与当前项绝对相关至少为 $c$ 的项。规则之外的项之间可以任意相关。用小区间的宽度适配每一项残差的标准差，避免在 $c$ 很小时损失指数因子。

## 1　初次入选和实际份额

设 $a=z_\alpha\ge2$，其余基本记号见 [174 第 1 节](174-core.md)。设 $S$ 是所有双侧成功集合的并，若无则为空。它非空时本身成功，因为扩大总质量使门槛降低。记 $q=w(S)$。对每个 $i$ 定义
$$
H_i=\frac1\alpha E\left[\frac{\mathbf1_{\{i\in S\}}}{q}\right],
\qquad F=\alpha\sum_i w_i H_i ,
$$
空集时分式为零。以下固定 $i$，给其他方向变号使 $r_j=\langle u_i,u_j\rangle\ge0$，变号不影响双侧检验。用样本的整体符号使 $x=|X_i|$，则
$$
Y_j(x)=r_j x+V_j,\qquad V_j=\langle u_j,W\rangle,\quad
\sigma_j=\sqrt{1-r_j^2},\qquad |Y_j(x)|=|X_j|.
$$
$W$ 是独立的 $u_i^\perp$ 标准高斯，$x$ 的密度是 $g=2\phi$。这是正交分解后用 $X_i$ 的符号乘整个样本所得。

固定 $0<c\le1$，记 $J=\{j:r_j\ge c\}$。另作一个仅使用 $J$ 中成员的检验，保留原质量，且仅用正向 $Y_j(x)$ 达标。记 $Q(x)$ 为这个规则最大成功集合的原权重，若该集合不含 $i$ 则置零。所有候选集合一旦成功就保持成功，$Q$ 不减。记 $X$ 为 $Q$ 首次为正的点，$p=G(X)/\alpha$。因单项和闭条件，$a\le X\le z_{\alpha w_i}$ 且 $Q(X)\ge p$。记
$$
D=E\Delta,\qquad
\Delta=1-\int_X^\infty\frac{g(x)}{\alpha Q(x)}\,dx,\qquad
C(W)=\int_{\{i\in S,\ x<X\}}\frac{g(x)}{\alpha q}\,dx .
$$
$Q(x)>0$ 时双侧 $q\ge Q(x)$。在积分中用 $p$ 代替 $Q$ 恰好得到 1。故
$$
H_i\le 1-D+E C(W),\qquad
\Delta\ge\frac{G(y)}{G(X)}\left(1-\frac p{Q(y)}\right)\ge0\quad(y\ge X). \tag{1}
$$

## 2　中位数控制

设 $b$ 是 $X$ 的一个中位数。对处处可改变的绝对常数 $K<\infty$ 有
$$
E|X-b|\le K D/c. \tag{2}
$$
这是 [25 第 3.2 节](../001-050/25-vanishing.md) 在固定子集 $J$ 的用法。以下给出不需高斯等周定理的证明。

写 $z(v)=G^{-1}(\alpha v)$，$L(t)=P(X\le t)$。将 (1) 中定义 $\Delta$ 的积分用 $u=G(x)/\alpha$ 换元，再用 $1/p-1/Q=\int_p^Q v^{-2}\,dv$，得
$$
D=\int_0^1\frac{dv}{v^2}\int_0^v
\big[P(Q(z(u))\ge v)-L(z(v))\big]du .
$$
事实上 $Q(z(v))\ge v$ 等价于 $X\le z(v)$。当 $u\le v$ 时两事件嵌套，差值对应 $p<v$ 且 $Q(z(u))\ge v$，它自动要求 $u\le p$。

令 $t=z(v)$，$E_t=\{W:X\le t\}$。当 $z(u)\ge t+1/t$ 时，第一事件包含 $E_t$ 的半径 $c/t$ 的开邻域，因为 $J$ 中每个斜率都至少为 $c$。若 $E$ 是高斯测度为 $l$ 的闭集，$0<d\le1$，则其开 $d$ 邻域比原集多出的概率至少为 $k d\min(l,1-l)$，$k>0$ 绝对。可如下验证。取 $f(w)=\min(1,\mathrm{dist}(w,E)/d)$。若邻域增量小于 $(1-l)/2$，则 $P(f=1)\ge(1-l)/2$。用独立高斯 $W,W'$ 并沿 $W\cos s+W'\sin s,\ 0\le s\le\pi/2$ 积分，位置和速度各为独立标准高斯，有
$$
l(1-l)\le E|f(W)-f(W')|\le\sqrt{\pi/2}\,E\|\nabla f(W)\|.
$$
此处 $E_t$ 是有限个闭多面体的并，距离函数分片光滑，沿路径绝对连续。梯度在函数值为 0 或 1 处几乎处处为零，其余处模至多 $1/d$。对本应用这已证明所需界。一般闭集也可用 Lipschitz 函数几乎处处可微。全空间、空集和零维均直接成立。

于是只取 $u\le G(t+1/t)/\alpha$，用 $G(t+1/t)/G(t)\ge k>0$ 及 $|dv|/v\ge t\,dt$，即得 $D\ge k c\int_a^\infty\min(L(t),1-L(t))dt$，给出 (2)。

## 3　小区间

设 $\lambda_j=(1-r_j)/(1+r_j)$。我们有
$$
\boxed{\displaystyle D\ \ge\ \frac{k c^3}{b^2}
\sum_{j\in J} w_j\sigma_j e^{-\lambda_j b^2/2}.} \tag{3}
$$
对每个 $j\in J$ 且 $\sigma_j>0$，取 $h_j=c\sigma_j/(100b)$ 和事件
$$
T_j=\{(1-r_j)b-4h_j\le V_j<(1-r_j)b-3h_j\}.
$$
除以 $\sigma_j$ 后中心靠近 $\sqrt{\lambda_j}b$，区间宽为 $c/(100b)$。在该区间的正态密度至少为 $k e^{-\lambda_j b^2/2}$，故 $P(T_j)\ge k(c/b)e^{-\lambda_j b^2/2}$。

只看 $T_j$ 且 $|X-b|\le h_j$ 的项。此时 $X-5h_j\le Y_j(X)<X-2h_j$。若 $j$ 在 $Q(X)$ 的集合中，则 $Q(X)\ge G(X-2h_j)/\alpha$。由 (1) 取 $y=X$ 并用正态风险率至少为自变量，得到 $\Delta\ge k b h_j$。对此类项可取最大值，从而控制其 $w_j$ 加权和。

若不在集合中，则把纵坐标统一提高至 $y=X+1/(20b)$，所有这些项都达到 $X$，故和原集合的并成功。记这类项质量为 $m$，则 $Q(y)\ge p+m$。若有这样一项，$X\le b+1/(100b)$，故 $G(y)/G(X)\ge k$。由 (1) 得 $\Delta\ge k m$，也控制这类项的 $\sum w_j b h_j$。合计得
$$
k\sum_jw_j b h_j P(T_j)
\le D+K b E|X-b|\le K b D/c .
$$
这里在 $|X-b|>h_j$ 时用 $h_j\le |X-b|$，各项权重和至多 1。代入各区间的概率下界即得 (3)。不同项的区间事件不需要独立。$\sigma_j=0$ 的项在 (3) 右边为零。

## 4　未入选前的额外份额

当 $J$ 包含全部下标时，
$$
E C\le \frac{K\alpha}{c^2}\sum_{j}w_j\sigma_j e^{-r_j a^2/(1-r_j)} . \tag{4}
$$
$r_j=1$ 的项直接取零。当 $J$ 只含部分下标时，对 $U\ge a$ 且 $cU^2\le1$ 有
$$
E C\le K\alpha (1+U^2)/c
+\int_U^\infty (x+1/x)P(X>x)\,dx . \tag{5}
$$

证明。按 $z=G^{-1}(\alpha q)$ 分段，$s=\sqrt{a^2+k},\ t=\sqrt{a^2+k+1}$，只看 $s\le z<t$。有 $x\ge z$，$q\ge q_t=G(t)/\alpha$，$G(s)/G(t)\le K$。将双侧入选成员中属于 $J$ 且正向达标的称为保留部分，质量 $q_+$，包括 $i$。其余部分质量至多 $q_t B_s$，其中
$$
B_s=q_t^{-1}
\left(\sum_{j\in J}w_j\mathbf1_{\{-V_j\ge(1+r_j)s\}}
+\sum_{j\notin J}w_j\mathbf1_{\{|V_j|\ge s-cU\}}\right).
$$
有组外项时这里先只算 $x\le U$。没有组外项时不限制 $x$。

这段积分至多 $G(s)/G(t)$。若 $B_s<1/2$，有 $q_+>q/2$。把 $x$ 提高 $(z(q_+)-z)/c$，其中 $z(q_+)=G^{-1}(\alpha q_+)$，即足以使保留部分在局部规则成功。故
$$
0<X-x\le\frac{\log(q/q_+)}{cs}\le\frac{2B_s}{cs}.
$$
本段的所有 $x$ 都共享同一上端 $X$，被积函数至多 $g(s)/G(t)\le Ks$，所以无论 $B_s$ 大小，整段积分至多 $K B_s/c$。

对 $j\in J$，由正态尾比，单项概率除以 $q_t$ 至多
$$
K\alpha\,\sigma_j\exp[-r_j s^2/(1-r_j)] .
$$
对所有段求和的几何级数因子至多 $K/c$，即得 (4)。若计组外项且 $x\le U$，有 $s\le U$，所以每项概率除以 $q_t$ 至多 $G(s-cU)\alpha/G(t)\le K\alpha$，这里用 $cU^2\le1$。段数至多 $1+U^2$。最后在 $x>U$ 直接用 $g(x)/(\alpha q)\le g(x)/G(x)\le x+1/x$，得到 (5)。
