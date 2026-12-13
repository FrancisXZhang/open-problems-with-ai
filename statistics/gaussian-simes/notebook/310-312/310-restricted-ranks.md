# 310　在同一凸集上分开控制两段排名

2026-12-13。局部证明草稿，待独立复核。[312](312-two-factors.md) 给出固定 5% 的具体结论。本篇允许任意多个共同因素。

## 1　模型和结论

取相互独立的高斯向量 $Y\sim N_d(0,I)$、$E\sim N_m(0,S)$。全文对称中心均为原点。$S$ 是任意半正定相关矩阵。令
$$
 Z_i=b_i\langle v_i,Y\rangle+\sqrt{1-b_i^2}\,E_i,\qquad
 \|v_i\|=1,\quad 0\le b_i<1 .
$$
取正权重 $w_i$ 合计 1。记 $G(s)=2\bar\Phi(s)$，$p_i=G(|Z_i|)$，$W=\operatorname{diag}(w_i)$，
$$
 L=\|W^{1/2} S W^{1/2}\|_{\rm op},\qquad
 N(q)=\sum_i w_i\mathbf1_{\{p_i\le\alpha q\}},\qquad
 F=\Pr\{\exists q\in(0,1]:N(q)\ge q\}.
$$
存在这样的 $q$ 时也可用 $N(q)$ 作见证，因为 $N$ 不减。故只需考虑有限个子集的权重。等权时可取 $q=k/m$，正是双侧 Simes 事件。下文的“小排名”包括所有 $0<q\le q_0$ 的见证，不要求 $q$ 是子集权重。

设 $0<\alpha<1$，$M>k_0>0$，$L\le1/M$，取 $q_0=k_0/M$，要求 $e\alpha q_0<1$，$e$ 为自然常数。取 $\rho>1$，$0<t<1/\rho$。假设 $K$ 是 $Y$ 空间中的关于原点对称的凸集，满足
$$
 \mathbb E[N(q)\mid Y=y]\le t q
 \qquad (y\in K,\ 0<q\le1). \tag{1}
$$
令 $T(x)=-\log G(|x|)$，$s=G^{-1}(e\alpha q_0)$，
$$
 A_i(y)=\frac{\mathbb E[(T(Z_i)-T(s))_+\mid Y=y]}{\alpha q_0},
 \qquad H=k_0(t\rho-1-\log(t\rho))>0 .
$$
则
$$
 \boxed{\quad F\le
 \Pr(Y\notin K)+\alpha\sum_i w_i\mathbb E[\mathbf1_K(Y)A_i(Y)]
 +\frac{e^{-H}}{1-e^{-H(\rho-1)}} .\quad} \tag{2}
$$

## 2　小排名与限制在凸集内的极大不等式

采用 [Zijian Wei 的定理 2.1 及推论 2.2](https://arxiv.org/pdf/2611.40273#page=3) 中的对数积分方法。这里从指定的 $K$ 和指定的排名上限开始。令 $r_0=T(s)$，对 $r\ge r_0$ 定义
$$
 V_r=e^r\sum_i w_i (T(Z_i)-r)_+ .
$$
可把 $(Y,E)$ 线性表示为同一个标准高斯向量的像，允许 $S$ 奇异。$T$ 偶凸，因为正态风险率递增。故 $V_r$ 是底层向量的非负偶凸函数。任取其空间中的中心对称凸集 $D$，则
$$
 r\longmapsto\mathbb E[\mathbf1_D V_r]\quad\text{不增}. \tag{3}
$$
事实上，给定某个单位投影 $Z_i=x$ 时，$D$ 的条件概率可取为偶且在正半轴不增的函数。将高斯密度乘凸集指示，再沿正交补积分，用 Prékopa 定理即可，见 [306 第 1 节](../305-309/306-smoothed-maximal.md)。而 $T(Z_i)$ 服从单位指数分布，用 $e^r(T(Z_i)-r)_+$ 加权后密度为 $(z-r)_+ e^{-(z-r)}$，仅随 $r$ 右移，故 (3) 成立。

从 $\{Y\in K\}$ 开始，在任意以 $r_0$ 为起点的有限递增网格上，第一次达到 $V_r\ge h$ 后保留该值。每次更新只在此前全部 $V_r<h$ 且 $Y\in K$ 的集合上进行，此集合仍为中心对称凸集。由 (3)，停止时的积分至多为 $\mathbb E[\mathbf1_K V_{r_0}]$。未达到者非负，故 $K$ 内过线概率至多为此数除以 $h$。用可数稠密网格、连续性及从下方趋于 $h$ 的门槛，得到连续参数结论。

若 $N(q)\ge q$ 且 $q\le q_0$，取 $r=-\log(e\alpha q)\ge r_0$，被计入者各有 $T(Z_i)\ge r+1$，所以 $V_r\ge1/(e\alpha)$。取此门槛后得到的概率上界恰为 (2) 右侧第二项。整个比较在底层高斯空间上进行，未要求给定 $Y$ 后仍有中心对称性。

## 3　大排名与残差的最大特征值

给定 $Y=y\in K$，记 $\pi_i=\Pr(p_i\le\alpha q\mid Y=y)$。因
$$
 S\preceq L W^{-1}=\operatorname{diag}(L/w_i),
$$
可对残差用 [Chen、Dafnis 和 Paouris 定理 1(i)](https://arxiv.org/pdf/1306.2410#page=2)，取指数 $L/w_i\ge1$，函数取为 $\exp(z w_i\mathbf1_{\{p_i\le\alpha q\}})$。定理允许退化联合高斯。对 $z>0$ 得
$$
 \mathbb E[e^{zN(q)}\mid Y=y]
 \le\prod_i (1+\pi_i(e^{zL}-1))^{w_i/L}
 \le \exp\{(e^{zL}-1)t q/L\}. \tag{4}
$$
最后用了 $1+u\le e^u$ 和 (1)。

对 $j\ge0$，置 $q_j=q_0\rho^j$，仅考虑 $q_j\le1$ 的区间。在 $[q_j,\min(q_{j+1},1)]$ 任一点过线都要求 $N(\min(q_{j+1},1))\ge q_j$。用 (4) 及 $z=L^{-1}\log(1/(t\rho))$，该区间的条件概率至多为
$$
 \exp\{-q_j(t\rho-1-\log(t\rho))/L\}\le e^{-H\rho^j}.
$$
以 $\rho^j\ge1+j(\rho-1)$ 求和，得到 (2) 末项。这对 $K$ 中每个 $y$ 成立。最后把 $K$ 外的概率加一次，完成证明。
