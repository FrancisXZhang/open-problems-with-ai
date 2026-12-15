# 757　把一个多项差分的绝对值分给一对检验

2026-12-15。解析证明草稿，待独立复核。沿用 [756](756-pivotal-bands.md)。写 $D(t,s;r)$ 为只含质量 $t,s$、相关 $r$ 的两个标准高斯双侧检验的余量，即 $t+s$ 减拒绝概率。相关均可变号取非负。

## 1　二元下界

取 $a=\min(t,s),\ M=\max(t,s),\ w=t+s$。存在固定的充分小 $\theta>0$ 和更小的 $r_0>0$，对 $0\le r\le r_0$ 及充分小 $w$ 有
$$
 D(t,s;r)\ge
 \begin{cases}
 c\,a M r^2 \ell(a),& r^2\ell(a)\le\theta\ell(M),\\
 c\,a M^{1-\delta},& r^2\ell(a)>\theta\ell(M)
 \end{cases} \tag{1}
$$
其中 $\delta>0$ 为固定常数，可取小于 $1/4$。$\theta$ 可先取得足够小，使 [756](756-pivotal-bands.md) 第二行适用。

由 [749 式 (2)](749-single-pair.md)，取小质量项的贡献，令 $z=z_w,\ d=\sqrt{1-r^2}$，$H(x)=\Pr(|rx+dN|\ge z)$，则
$$
 D(t,s;r)\ge a\int_{1/2}^1 [H(z_{va})-H(z_{vw})]\,dv .
$$
记 $x_0=z_{vw}, x_1=z_{va}$。对充分小的 $w$，$z^2$ 与 $\ell(M)$ 可用绝对常数互相控制，$x_1^2$ 与 $\ell(a)$ 同理，且 $z\le x_0\le2z$。由风险率上界 $g(x)/G(x)\le2x$ 在 $x\ge1$ 成立，有 $x_1^2-x_0^2\ge\log(w/a)$。

第一种情形取 $\theta$ 足够小使 $r x_1\le z/4$。对 $x_0\le x\le x_1$，
$$
 H'(x)=\frac r d\phi(z)
  \exp\left(\frac{2rzx-r^2(z^2+x^2)}{2d^2}\right)
  (1-e^{-2rzx/d^2})\ge c r^2 z x\phi(z).
$$
因为 $r^2x^2\le rzx/4$，$r^2 z^2\le rzx/4$，并有 $e^{3u/4}(1-e^{-2u})\ge c u$ 对 $u\ge0$ 成立。积分后用 $z\phi(z)\ge c w\ell(M)$ 和 $\ell(M)\log(w/a)\ge c\ell(a)$。末式由 $\log(w/a)\ge\max(\log 2,\log(M/a))$ 得到。

第二种情形存在仅依赖 $\theta$ 的 $0<\beta<1/8$，使 $rx_1\ge 4\beta z$。把 $r_0$ 取得足够小，则 $rx_0\le\beta z$，并有 $(1-4\beta)/d\le1-3\beta$。故
$$
 H(x_1)-H(x_0)\ge\bar\Phi((1-3\beta)z)-2\bar\Phi((1-\beta)z)
 \ge c\,M^{1-\delta}.
$$
末步用 Mills 界并选 $(1-3\beta)^2<1-\delta<1$。得到 (1)。

## 2　只保留全部 $k$ 条相关共同出现的部分

对 $K=\{1,\ldots,k\}$，记 $r^I_i=r_i\mathbf1_{\{i\in I\}}$。设
$$
 C_K=\sum_{I\subseteq K}(-1)^{k-|I|}F(r^I).
$$
若 $R^2\ell(s)\le\epsilon_0\ell(b)$，$b$ 充分小，$\epsilon_0$ 为充分小的绝对常数，则有某个标签 $j\in K$ 使
$$
 \boxed{\quad |C_K|\le C^k k!\,
 b^{\gamma(k-1)} \ell(s)^{k-1}
 D(t_j,s;r_j)\prod_{i\in K\setminus\{j\}}r_i^2,\quad} \tag{2}
$$
其中可取 $\gamma=\min(1/16,\delta/2)>0$。标签由下述规则选，不依赖样本。

$F$ 对各相关参数分别为偶函数。对全部参数在零点取二阶 Taylor 积分余项，得 $|C_K|\le\prod_i r_i^2\,\sup |D_K F|$。若对标签 $j$ 只作差不微分，则因子换为 $\prod_{i\ne j}r_i^2$，剩下用 756 第三行的 $M_J$。各 $r_i\ne0$ 时可直接比较因子，若有一项为零则 $C_K=0$。

**情形一。** 若 $\max t_i\ge s$，选最大质量 $t_j$，有 $t_j\ge b/(k+1)$。取 $\epsilon_0\le\min(\theta,r_0^2)$，则 $r_j^2 L\le\theta\ell(t_j)$，故
$$
 D(t_j,s;r_j)\ge c\,s t_j r_j^2 L .
$$
使用 756 第一行，$h\le s,\ L_b\le L$。去掉共同因子 $C^k k! L^{k-1} D(t_j,s;r_j)\prod_{i\ne j}r_i^2$ 后，两个上界剩余的幂分别至多
$$
 b^{3k/4-\xi-1},\qquad b^{k-2+1/8-k\xi}.
$$
这里及下文把 $k+1$ 并入 $C^k$。两指数在 $k\ge2$ 时都至少为 $(k-1)/16$。

**情形二。** 若 $s>\max t_i$，选最小质量 $t_j=h$，有 $s\ge b/(k+1)$。若 $r_j^2\ell(h)\le\theta L$，由 (1) 下界为 $c h s r_j^2\ell(h)$。用 756 第二行，因 $L\le\ell(h)$，剩余幂同上。

**情形三。** 其余仍取最小质量 $t_j=h$。由 (1) 下界为 $c h s^{1-\delta}$。对 $j$ 只作差，用 756 第三行。此时 $m=k-1$，剩余幂分别为
$$
 b^{3k/4-\xi-1+\delta},\qquad b^{k-2+\delta}.
$$
指数均至少为 $\gamma(k-1)$。这一步没有把特别小的质量引起的 $\ell(h)$ 留到求和时。三种情形合起来即得 (2)。
