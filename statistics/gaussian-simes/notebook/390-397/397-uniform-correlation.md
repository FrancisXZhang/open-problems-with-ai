# 397　只依赖最大相关的相对误差上界

2026-12-14。解析证明草稿，待独立复核。接 [390](390-count-energy.md) 至 [394](394-uniform-ratio.md)。与 [396](396-correlation-scale.md) 不同，这里不需要关于相关分布形状的条件，代价是保留正误差。

## 1　命题

设 $Z\sim N_m(0,R)$，$m\ge2$，$p_i=2\Phi(-|Z_i|)$。令
$$
 F_R(\alpha)=\Pr(\exists k:p_{(k)}\le k\alpha/m),\qquad
 \delta=\max_{i\ne j}|R_{ij}| .
$$
存在绝对常数 $C$，使同时对所有有限 $m$、所有半正定相关阵和 $0<\alpha<1$
$$
 \boxed{\qquad \frac{F_R(\alpha)}{\alpha}\le1+C\delta^{1/9} .\qquad}\tag{1}
$$
特别地，给定任何正的相对容差，都存在独立于维数和显著性水平的正相关上限，使超出量至多为该容差乘名义水平。没有定出 $C$ 的实用数值，指数未优化。此式既不排除任意小的正超出量，也不说明在固定 $\delta>0$ 时有精确的 Simes 界。

$\delta=0$ 用独立等式，见 [375 第 4 节](../370-376/375-fixed-radius.md)。取 $d=\delta^{1/9}$，只须考虑 $d>0$ 充分小，因为 [306 式 (4)](../305-309/306-smoothed-maximal.md) 给出统一的 $e$ 倍界。写 $h=1/\alpha,\ B=\log(mh)$，各权重取 $1/m$。用 394 第 2 节，过线只需看 $[0,B]$。

## 2　足够长的区间

设 $Bd^3\ge100\log(1+B)$。沿用 [392](392-rotation.md) 中的 $V=(1-d^3)B,\ \rho=d^5,\ L=1000\log(1/d)$。这次重新验证 392 中依赖该篇式 (1) 的部分。因为 $\delta=d^9<\rho$，在 [391 式 (2)](391-log-gradient.md) 的 $N_t$ 中只剩对角。由 $0\le S_i(t)\le e^t$ 和 $\mathbb E S_i(t)\le1/(1-d)$，直接有
$$
 \int_0^V\mathbb E N_t\,dt
 \le\frac{1}{m^2 h^2}\sum_i\int_0^V\mathbb E S_i(t)^2\,dt
 \le \frac{2e^V}{mh^2}
 =\frac2h e^{-Bd^3}.
$$
这取代了用完整 $M_B$ 估计的项。因 $B\ge\log2$，本节前提在 $d$ 充分小时保证 $B\ge100$ 且 $d^3\ge1/B$。于是 $e^{-Bd^3}\le(1+B)^{-100}\le d^{45}$。由 391 第 3 节的分支估计和 392 式 (3)，网格失败概率仍至多
$$
 \frac{C L^{10}}{h d^{41}}(d^{45}+2e^{-Bd^3})\le C'd/h .
$$
第 392 篇截断积分时只用 $L$ 和 $d$。第 [393 篇](393-moving-noise.md) 所需末段条件 $V\ge20,\ B\le2V,\ (B-V)/(V d^2)\le2d,\ e^{-V}\le d$ 仍成立。故可照用其第 2 至 4 节，得 $hF_R(1/h)\le1+Cd$。

## 3　较短区间上近似最大值

余下 $Bd^3<100\log(1+B)$。令 $\ell=\log(1/d)$，则 $B\le 1000d^{-3}\ell$，因为 $\log(1+x)/x$ 递减，且 $x=1000d^{-3}\ell$ 处有 $xd^3>100\log(1+x)$ 对充分小的 $d$ 成立。

对任意输入 $x\in\mathbb R^m$，定义 $W_i=T(|x_i|)$，这里 $T=-\log(2\bar\Phi)$ 采用 [390](390-count-energy.md) 的记号。记 $M(x)=\sup_{t\ge0}H_t(x)$。用 $0,d,2d,\ldots,\lfloor B/d\rfloor d$ 作为网格，共 $N$ 点。取
$$
 S_i(v)=e^v\exp(-(v-W_i)_+/d),\quad
 F_v(x)=\log\left(\frac1m\sum_i S_i(v)\right),\quad
 q=\frac{1+\log N}{d},\quad
 G(x)=\frac1q\log\sum_v e^{q F_v(x)} .
$$
有 $\max F_v\le G\le\max F_v+d$。若 $M(x)\ge h$，可取不超过 $B$ 的见证时间及其左网格点，得到 $G(x)\ge\log h-d$。对于任何 $x$，由 [391 第 1 节](391-log-gradient.md) 的向前段平均，
$$
 \frac1m\sum_i S_i(v)\le U_v\le M(x)/(1-d),\qquad
 G(x)\le\log M(x)+3d .
$$
取值域 $[0,1]$ 的固定 $C^2$ 非减函数 $\chi$，在 $(-\infty,-2]$ 为零，在 $[-1,\infty)$ 为 1。令 $J(x)=\chi((G(x)-\log h)/d)$，则
$$
 \mathbf1_{\{M(x)\ge h\}}\le J(x)\le\mathbf1_{\{M(x)\ge he^{-5d}\}} .\tag{2}
$$

## 4　只需混合偏导的高斯插值

置 $K=\sqrt{A(B)}/d$。按各 $S_i(v)$ 的相对份额 $\pi_i=S_i(v)/\sum_j S_j(v)$，
$$
 |\partial_i F_v|\le K\pi_i,\qquad
 |\partial_{ij} F_v|\le K^2\pi_i\pi_j\quad(i\ne j).
$$
因为单项对数导数只在 $|x_i|\le z(v)$ 时可能非零。将 $G$ 看成各 $F_v$ 的平滑最大值，其一阶偏导为带权平均，二阶混合偏导为混合偏导的带权平均加上 $q$ 乘两个一阶偏导的加权协方差。故
$$
 \sum_i|\partial_iG|\le K,\qquad
 \sum_{i\ne j}|\partial_{ij}G|\le (1+2q)K^2 .
$$
最后用链式法则，得到
$$
 \sum_{i\ne j}|\partial_{ij}J|
 \le C\frac{(1+B)(1+\log N)}{d^4}\mathbf1_{\{M(x)\ge he^{-5d}\}} .\tag{3}
$$
以上按几乎处处取值。对每个 $i$，单项折点只在固定坐标超平面上。$J$ 对该坐标连续且分段光滑。再对不同坐标 $j$ 积分时，$\partial_i J$ 对 $x_j$ 仍连续且分段光滑，所以 (3) 也给出混合弱导数的界，不涉及对角二阶导数。

在 $0\le u<1$ 上，令 $X^u$ 为协方差 $\Sigma_u=(1-u)I+uR$ 的中心高斯。对高斯密度求导得到
$$
 \frac{d}{du}\mathbb E J(X^u)
 =\frac12\sum_{i\ne j} R_{ij}\,\mathbb E\,\partial_{ij}J(X^u).
$$
确实，对密度本身，时间导数为密度乘
$(x^\top\Sigma_u^{-1}(R-I)\Sigma_u^{-1}x-\operatorname{tr}(\Sigma_u^{-1}(R-I)))/2$，恰为相应混合空间偏导之和。分部积分两次即得上式。每个远离 1 的闭区间都有高斯可积包络。用 306 式 (4) 在全部中间分布上给 (3) 中的事件概率上界 $e^{1+5d}/h$。积分后由有界连续性让 $u\uparrow1$，包括 $R$ 奇异时，得到
$$
 h|\mathbb E J(Z)-\mathbb E J(X^0)|
 \le C\delta(1+B)(1+\log N)d^{-4}
 \le C'd^2\ell^2\le C''d .
$$
最后用 $\delta=d^9$，$B=O(d^{-3}\ell)$，$\log N=O(\ell)$。由独立等式及 (2)，$h\mathbb E J(X^0)\le e^{5d}$，其中 $he^{-5d}\le1$ 时直接用 $J\le1$。代回 (2) 得 (1)。

## 5　两个区间的作用

第 4 节单独使用时会损失随 $B$ 增大的因子。第 2 节需要最后一段足以压低对角误差。两段取同一个 $d$，从而最终的误差不含 $B$。这里没有使用 [361](../355-361/361-bounded-moment.md) 的高阶展开，也不依赖第 395 篇的严格余量。
