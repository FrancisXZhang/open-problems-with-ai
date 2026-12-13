# 327　从原始相关矩阵得到有限维判据

2026-12-13。局部证明草稿，待独立复核。输入为相关矩阵、权重与显著性水平。下述投影可直接由加权相关矩阵的特征分解构造。无需给定检验分组，邻居集合可重叠。

## 1　记号和条件

设 $Z_i=\langle a_i,Y\rangle$，$\|a_i\|=1$，$Y$ 标准高斯。相关矩阵 $R=(\rho_{ij})$ 可奇异，相关可正可负。正权重 $w_i$ 合计 1。设
$$
 M=\sum_i w_i a_i a_i^\top,\qquad D_0=\|M\|_{\rm op},\qquad
 \beta_i(r)=\sum_{j:|\rho_{ij}|\ge r}w_j .
$$
若 $P$ 是正交投影，写
$$
 y_i=Pa_i,\qquad z_i=(I-P)a_i,\qquad
 \tau=\|(I-P)M(I-P)\|_{\rm op},\qquad
 \omega=\sum_{\|y_i\|>b}w_i .
$$
给定 $0<\alpha<1$，$h=1/\alpha$，$G(t)=2\bar\Phi(t)$。选 [326](326-horizon.md) 的甲组或乙组，使用其中的 $a,b,\sigma,S,c$。写
$$
 \eta=c/(16S^2),\qquad q_*=hG(S) .
$$
对显著性水平加如下限制。

* 甲组取 $0<\alpha\le0.05$。这里 $G(a)>0.05$。
* 乙组取 $0<\kappa\le1/4,\ 0<\alpha\le1-2\kappa$，并要求
$$
 D_0\le\kappa^2G(a)^2/a^4,\qquad
 \frac{\kappa^2 hG(a)}{2D_0}\ge\log\frac{2h}{\kappa\eta}. \tag{1}
$$
若 $hG(a)>1$ 可省略第二条。

取 $0<d<r<1$，$0<w\le1$，$x\ge a$，要求
$$
 G(x)\le w/(16h),\qquad
 (r-d)\sqrt{S^2-2}\ge x+\sqrt{2\log(e/\eta)},\qquad
 \xi:=\sum_{\beta_i(r)<w}w_i\le\eta/e . \tag{2}
$$
这里 $e$ 为自然常数。最后要求
$$
 \omega\le\eta q_*,\qquad \omega+\tau/d^2\le w/2,\qquad
 \tau\log(2h/\eta^2)\le q_*\eta^2\sigma^2 . \tag{3}
$$
设 $N(q)=\sum_i w_i\mathbf1_{\{G(|Z_i|)\le\alpha q\}}$，则
$$
 \boxed{\qquad F:=\Pr\{\exists q\in(0,1]:N(q)\ge q\}
 \le \alpha(1-8\eta)<\alpha .\qquad}\tag{4}
$$

这些条件只要求存在一个合适的 $P$。例如令矩阵 $A$ 的列为 $\sqrt{w_i}a_i$，则 $M=AA^\top$，$A^\top A=\operatorname{diag}(\sqrt{w_i})R\operatorname{diag}(\sqrt{w_i})$。若按后一个矩阵的谱分解保留前 $n$ 项得到 $B$，可取 $P$ 为前 $n$ 个左奇异向量的投影，此时 $\|y_i\|^2=B_{ii}/w_i$，$\tau$ 为下一特征值。秩不足时取整个列空间。相同特征值内只需作一次一致的基选择。

## 2　共同因素与凸集

由 (2)，$x<S$ 且 $q_*<1$。取 $I=\{i:\|y_i\|\le b\}$。在 $I$ 上取 $v_i=y_i$，其余取 $v_i=0$。实际的 $Z_i$ 保持原分布。共同因素为 $Y_*=PY$，在投影空间内为标准正态。用于比较的 $M_t$ 采用 326 的定义，与本篇无下标的矩阵 $M$ 区分。此时 $D=\|\sum_i w_i v_i v_i^\top\|_{\rm op}\le D_0$。

令 $h'=h(1-4\eta)$。甲组有 $h'\ge19.9$，乙组由 $4\eta\le\kappa$ 得 $h'\ge1/(1-\kappa)$。令 $K$ 为 $a\le t\le S$ 上始终 $M_t<h'-e_t$ 的事件，视为 $Y_*$ 所在的对称凸集。由 326 式 (1)，
$$
 \Pr(Y_*\notin K)\le
 \frac{1-16\eta}{h(1-4\eta)}\le\alpha(1-12\eta). \tag{5}
$$

## 3　凸集内的很小排名

给定 $Z_i=z$，邻居的共同投影 $\langle v_j,Y_*\rangle$ 是条件高斯。对 $j\in I$，其均值是 $(\rho_{ij}-\langle z_i,z_j\rangle)z$，方差至多 1。由
$$
 \sum_j w_j\langle z_i,z_j\rangle^2\le\tau\|z_i\|^2\le\tau ,
$$
若 $\beta_i(r)\ge w$，则有至少 $w/2$ 的权重满足 $j\in I$ 且 $|\langle y_i,y_j\rangle|\ge r-d$。这一结论也用于 $i\notin I$，此时仍然用实际的 $y_i$ 做条件化。

令 $s=G^{-1}(e\alpha q_*)=G^{-1}(eG(S))\ge\sqrt{S^2-2}$，用的是正态风险率至少为自变量。若 $|z|\ge s$，上述邻居的均值绝对值至少为 $x+\sqrt{2\log(e/\eta)}$。每一个未达到绝对值 $x$ 的概率至多 $\bar\Phi(\sqrt{2\log(e/\eta)})\le\eta/(2e)$。条件方差为零时同样成立。

若达到的权重至少 $w/4$，则 Jensen 不等式和 $L(0)=1/2$ 给出 $M_x\ge w/(8G(x))\ge2h$，不在 $K$ 内。因此在 $K$ 中，上述邻居中至少一半权重未达到。按条件期望估计，
$$
 \Pr(Y_*\in K\mid Z_i=z)\le\eta/e
 \quad(\beta_i(r)\ge w,\ |z|\ge s).
$$
用 [310 第 2 节](../310-312/310-restricted-ranks.md) 的小排名积分，从底层凸集 $\{Y:Y_*\in K\}$ 开始，只涉及 $|Z_i|\ge s$，每项去掉凸集限制后的平均得分为 $e$。故
$$
 \Pr\{Y_*\in K,\ \exists q\le q_*:N(q)\ge q\}
 \le e\alpha(\xi+\eta/e)\le2\alpha\eta .\tag{6}
$$
此处及下文的 $q$ 均限制在 $(0,1]$ 内。

## 4　凸集内的中间排名

在 $q_*\le q\le\min(1,hG(a))$，令 $t=G^{-1}(\alpha q)$。只计算 $I$ 中的实际过线权重 $N_I(q)$，在 $K$ 中有
$$
 \mathbb E[N_I(q)\mid Y_*]\le G(t)M_t\le(1-4\eta)q .
$$
这里 $I$ 中每项给定 $Y_*$ 的边际与比较中的条件高斯一致。$I$ 之外总权重至多 $\eta q_*$，故实际成功要求 $N_I(q)\ge(1-\eta)q$。在 $I$ 上，标准化残差的加权相关矩阵的算子范数至多 $\tau/\sigma^2$，因残差向量为 $z_i/\|z_i\|$ 且 $\|z_i\|\ge\sigma$。$I$ 非空，故 $\tau>0$。

按 [310 第 3 节](../310-312/310-restricted-ranks.md) 的高斯指数矩不等式，从 $q_*$ 以公比 $1+\eta$ 分段，末段右端截到所需区间的上限。以每段左端 $q_j$ 的 $(1-\eta)q_j$ 为目标，右端条件均值与目标之比至多
$$
 p=\frac{(1-4\eta)(1+\eta)}{1-\eta}\le1-2\eta .
$$
于是首段指数下界为
$$
 H_2=(1-\eta)q_*\frac{\sigma^2}{\tau}(p-1-\log p)
 \ge q_*\eta^2\sigma^2/\tau\ge\log(2h/\eta^2)>1 .
$$
用 $1-e^{-H_2\eta}\ge\eta/2$，所有段合计至多为 $2e^{-H_2}/\eta\le\alpha\eta$。权重在 $I$ 上未重新归一化，所用指数矩估计只涉及其加权相关矩阵与条件均值。

## 5　早期门槛

若 $q\ge hG(a)$ 的区间非空，则使用乙组。在全空间直接对原始 $Z$ 用同一指数矩不等式，公比 $1+\kappa$，目标为每段左端的权重。相应均值比至多为 $\alpha(1+\kappa)\le1-\kappa$。由 (1)，首段指数至少为 $H_1=\kappa^2 hG(a)/(2D_0)\ge\log(2h/(\kappa\eta))>1$。本段合计至多为 $2e^{-H_1}/\kappa\le\alpha\eta$。将这两段与 (5)、(6) 相加即得 (4)。

## 6　一个可加任意相关检验的有限算例

取能被 8 整除的 $m_0\ge10^{100}$，将原始指标分为四个等大组，组内成对。令 $a_g^*$ 为正四面体的四个单位顶点。用独立的三维标准正态 $Y$ 和独立标准正态 $N_{gj}$ 取
$$
 Z_{gj,\pm}=\sqrt{0.60}\langle a_g^*,Y\rangle\pm\sqrt{0.40}N_{gj}.
$$
在保持这些指标联合边际不变的前提下，添加 $k\le5\cdot10^{-100}m_0$ 个标准高斯检验，允许任意联合高斯扩充。对全部 $m=m_0+k$ 个等权检验，取 $\alpha=0.05$，则
$$
 F\le0.05(1-1.4\cdot10^{-11}).
$$

使用甲组，取 $P$ 为原始三维共同因素空间的投影。原始 Gram 向量可以等距嵌入扩充系统的表示中，因为原始 Gram 矩阵不变，必要时增加无关维数。这一投影对每个原始项给出 $\|y_i\|^2=0.60$。原始残差成对相反，故
$$
 \omega\le k/m\le5\cdot10^{-100},\qquad
 \tau\le(0.80+k)/m\le5.8\cdot10^{-100}.
$$
同组不同对间相关为 0.60，故取 $r=0.60$ 时每个原始行有 $\beta_i(r)\ge(m_0/4-2)/m\ge0.24$。取
$$
 d=0.005,\quad w=0.24,\quad x=3.4,\quad S=18.4 .
$$
此时 $\xi\le k/m$。由[区间核算](../checks/certify_horizon.py)及[输出](../results/horizon-checks.txt)，$\eta>1.8\cdot10^{-12}$，式 (2) 的第二条左端比右端大 $0.029$ 以上，且
$$
 G(x)<0.00068,\qquad
 \eta q_*>4.8\cdot10^{-86},\qquad
 \frac{q_*\eta^2\sigma^2}{\log(2h/\eta^2)}>6.2\cdot10^{-100}.
$$
从而 (2)、(3) 全部成立，结论由 (4) 得出。这里检验数依旧极大，只需计算几个标量即可核验这些充分条件。
