# 318　共同因素可以随检验数增长的一个显式条件

2026-12-13。局部证明草稿，待独立复核。本篇只用 [310](../310-312/310-restricted-ranks.md)、[313](313-signed-score.md) 至 [316](316-shift-maximal.md) 的论证。常数非常保守，主要用途是展示量词和允许的相关结构。

## 1　有限维结论

取 $Y\sim N_d(0,I)$，另取独立于 $Y$ 的 $E\sim N_m(0,S)$，$S$ 为任意半正定相关矩阵。设
$$
 Z_i=\langle v_i,Y\rangle+\sqrt{1-\|v_i\|^2}\,E_i,\qquad
 \|v_i\|^2\le b^2=3/5 .
$$
取双侧 p 值 $2\bar\Phi(|Z_i|)$，正权重 $w_i$ 合计 1，$F$ 为 [317](317-dense-shift.md) 的加权 Simes 拒绝概率。取 $W=\operatorname{diag}(w_i)$，令
$$
 L=\|W^{1/2}SW^{1/2}\|_{\rm op},\qquad
 \beta_i=\sum_{j:|\langle v_i,v_j\rangle|\ge1/2}w_j .
$$
这里 $\beta_i$ 用共同因素的协方差计算，不能将其直接替换成 $Z$ 的相关系数。给定 $0<\alpha\le1/20$ 和 $0<w\le1$，令 $\nu=\alpha w/5$。则
$$
 \boxed{\quad L\le\nu^{68},\qquad
 \xi:=\sum_{\beta_i<w}w_i\le\nu^{6.2}
 \quad\Longrightarrow\quad F\le\alpha(1-\nu^{5.4}/2)<\alpha.\quad} \tag{1}
$$
不限制 $d$，也不要求 $S$ 非奇异。

**例子。** 等权时取 $g$ 个等大组，各组共同因素的向量长度为 $b$，同组方向相同，组间方向任取。每组内部的标准化残差可成对互为相反数，各对之间独立。于是 $\beta_i\ge1/g$，$\lambda_{\max}(S)=2$，可用 $w=1/g$。在 5% 处，一个充分条件是
$$
 m\ge2(100g)^{68}.
$$
因此 $g$ 可随 $m$ 增长。取 $g$ 个正单纯形的单位顶点作各组方向，$g\ge4$，组间方向内积为 $-1/(g-1)$。整体相关阵可以奇异，行平均相关平方随 $g\to\infty$ 趋零。也可令同组单位方向分别在组中心的 $15^\circ$ 以内，各组中心任取，因为 $0.60\cos(30^\circ)>0.50$。这个条件即使 $g=1$ 也要求 $m\ge2\times10^{136}$，不适合作为应用中的样本量建议。

## 2　凸集外的概率

写 $h=1/\alpha$，令
$$
 x=\sqrt{2\log(5h/w)}>3,\qquad U=\sqrt{25x^2+2},\qquad q_0=hG(U).
$$
取 315 的 $u_i=v_i/b$，记 $K=K_U$。由 [316 第 3 节](316-shift-maximal.md) 对延长得分事件 $E_s$ 的证明，取终点趋向无穷，
$$
 h\Pr(Y\notin K)\le1-e_x\Pr(E_x),\qquad e_x=0.02x^{-3}e^{-x^2/3}.
$$
对任何 $\beta_i\ge w$ 的行，在 $\{|\langle v_i/\|v_i\|,Y\rangle|\ge 2b x\}$ 上，邻居 $j$ 沿该方向的条件均值绝对值至少为 $x$。固定此投影及正交补，将正交补分别取原值和反号，每个邻居至少在一侧满足 $|\langle v_j,Y\rangle|\ge x$。故至少一侧有邻居质量 $\ge w/2$ 达标。由 $C_x$ 的凸性及 $L(0)=1/2$（此处为 313 的切线函数），每个达标项对 $M_x$ 的单位权重贡献至少为 $1/(2G(x))$。因此至少一侧有
$$
 M_x\ge w/(4G(x))\ge5h/4 .
$$
正交补条件分布对称，且 $\xi<1$ 保证存在这样的行。故
$$
 e_x\Pr(E_x)\ge0.01 x^{-3}e^{-x^2/3}G(2bx)
 \ge0.004 x^{-4}e^{-23x^2/15}\ge e^{-2.7x^2}=:\Delta. \tag{2}
$$
中间用了 $G(2bx)\ge0.40 x^{-1}e^{-2b^2x^2}$，来自 Mills 下界。

## 3　凸集内的小排名

按 310 第 2 节用 $q_0$，令 $s=G^{-1}(e\alpha q_0)=G^{-1}(eG(U))$。因 $R(t)\ge t$，有 $G(U)\le e^{-1}G(5x)$，故 $s\ge5x$。又由 $h\le e^{x^2/2}/5$ 得 $q_0<1$。

给定 $Z_i=z$，$|z|\ge s$，若 $\beta_i\ge w$，则每个邻居的 $\langle v_j,Y\rangle$ 条件均值绝对值至少 $2.5x$，条件方差至多为 $0.60-0.50^2=0.35$。未达到绝对值 $x$ 的概率至多为 $\bar\Phi(1.5x/\sqrt{0.35})$，零方差时亦然。而在 $K$ 中，达到者的总质量小于 $w/2$，否则第 2 节给出的 $M_x$ 下界已使之过线。故邻居至少一半质量未达到，按期望估计有
$$
 \Pr(Y\in K\mid Z_i=z)\le G(1.5x/\sqrt{0.35})\le e^{-3.1x^2}.
$$
310 式 (2) 第二项只在 $|Z_i|\ge s$ 处积分。每项未限制在 $K$ 内时，$\mathbb E A_i=e$。弱行按 $\xi$ 计算，所以凸集内小排名的总概率至多为
$$
 e\alpha(\xi+e^{-3.1x^2})\le2e\alpha e^{-3.1x^2}\le\alpha\Delta/4 . \tag{3}
$$

## 4　凸集内的大排名

对 $q_0\le q\le1$，令 $t=G^{-1}(\alpha q)\in[a,U]$。由 $K$ 的定义，316 的条件尾比满足 $B_t\le M_t\le h-e_U$。因此
$$
 \mathbb E[N(q)\mid Y]\le (1-\epsilon)q,\qquad
 \epsilon=e_U/h,\qquad Y\in K .
$$
这里 $N(q)$ 采用 310 的记号。310 第 3 节的大排名论证只需在 $[q_0,1]$ 上有这个界，小排名部分单独用 (3)。取 $\rho=1+\epsilon/2$，$p=(1-\epsilon)\rho\le1-\epsilon/2$。用 $p-1-\log p\ge(1-p)^2/2$，得到几何分段的指数
$$
 H=(q_0/L)(p-1-\log p)\ge q_0\epsilon^2/(8L).
$$
此处直接用 $q_0/L$，等同于在 310 中取 $M=1/L,\ k_0=q_0/L$。因 $U\le5.1x$，Mills 下界给 $G(U)\ge(0.15/x)e^{-U^2/2}$，从而
$$
 q_0\ge(3/x)e^{-12.5x^2-1}\ge e^{-12.8x^2},\qquad
 \epsilon\ge \frac{0.10}{(5.1x)^3}\exp(-53x^2/6-2/3)\ge e^{-10.2x^2}.
$$
代入 $L\le e^{-34x^2}$ 即得 $H\ge e^{0.8x^2}/8>14x^2$。因此 $1-e^{-H(\rho-1)}\ge1-e^{-\epsilon/2}\ge\epsilon/4$。由 310 的求和，凸集内大排名的总概率至多为
$$
 4 e^{-H}/\epsilon\le\alpha\Delta/4 ,
$$
最后用 $h\le e^{x^2/2}/5$ 和 $0.8e^{-0.6x^2}<1/4$。与 (2)、(3) 相加即得 (1)，因为 $\Delta=\nu^{5.4}$。

本篇涉及 $x\ge3$ 的指数与幂次比较，均可取对数后求导，最紧处为 $x=3$。例如 (2) 最后一步只需 $0.004\exp((2.7-23/15)x^2)/x^4\ge1$，其对数导数为 $2(2.7-23/15)x-4/x>0$。见[常数核验](../checks/certify_shift.py)与[结果](../results/shift-checks.txt)。[局部代数](../shift.smt2)及[记录](../results/shift-algebra.txt)另查 12 项蕴含。这些步骤没有形式化证明全部高斯积分和停止比较。
