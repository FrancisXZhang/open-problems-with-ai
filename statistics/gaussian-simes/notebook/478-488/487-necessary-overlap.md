# 487　逼近等号时，较晚仍能保留的权重必须分散

2026-12-14。解析证明草稿，待独立复核。将 [435](../428-438/435-weight-necessity.md) 的必要条件扩展到只假设 $v\to0$ 的系统。使用 [478](478-late-crossings.md) 的记号及第 486 篇证明中的积分损失。以下 $1<h_-\le h\le h_+<\infty$。

## 1　命题

设 $v\to0$ 且 $hF(1/h)\to1$。任取 $s\to\infty$、固定 $K_0\ge1$，假设
$$
 0\le f_i=f_i(Z_i),\qquad \mathbb E f_i\le1,\qquad
 f_i=0\ \ (|Z_i|<z(s)),\qquad
 0\le d_i(Y)\le f_i,\quad\sum_i w_i d_i(Y)\le K_0 .
$$
写 $\lambda_i=w_i\mathbb E d_i$。则
$$
 \boxed{\qquad s^2\sum_{i,j}\lambda_i\lambda_j r_{ij}^2\to0 .\qquad}\tag{1}
$$
这里 $d_i$ 可依赖全部投影。原始检验仍然使用全部权重 $w_i$。

## 2　删除以及选取完整时间段

由 [459 式 (1)](../459-465/459-retained-pairs.md) 及 $z(s)^2\ge s$，
$$
 \sum_{i,j}\lambda_i\lambda_j \exp(s r_{ij}/4)\le5K_0 .
$$
特别地 $\sum_{i,j}\lambda_i\lambda_j(s r_{ij})^4\le C K_0$。对任何半正定矩阵 $D$，$\|D\|_{\rm F}=1$，写 $u'_i=s a_i^\top D a_i$。对任意子集 $I$，
$$
 \sum_{i\in I}\lambda_i u'_i
 \le\left\|s\sum_{i\in I}\lambda_i a_i a_i^\top\right\|_{\rm F}
 \le (C K_0)^{1/4}\left(\sum_{i\in I}\lambda_i\right)^{1/2}. \tag{2}
$$
最后一步把范数平方展开后用柯西不等式。特别地 $\sum\lambda_i u'_i$ 有界，$\{u'_i>M\}$ 的 $\lambda$ 总重为 $O(1/M)$。

在 [486](486-late-proof.md) 取初始区域为全空间，令 $\epsilon\downarrow0$、$A\to\infty$ 充分缓慢，使 $A=o(s)$，早于 $A$ 的越界概率趋零，全部误差趋零。在 $[s/4,s]$ 上还要求 $p(a)\to1$ 一致，段长为 $o(s)$。具体可按 $\epsilon=1/j$ 分批，先固定该批全部参数，在有限组 $d$ 上选足够大的 $A$，再让系统序号足够大，使 $s/A\ge j$、段长比及 $1-p(a)$ 小于 $1/j$、[461 式 (1)](../459-465/461-count-increments.md) 的早期界小于 $1/j$。这样没有交换极限。

取 [479](479-convex-deadline.md) 的 $K,s_i$。删去 $s_i<7s/8$ 的下标，删去的 $\lambda$ 总重至多
$$
 K_0/B+\delta/(1-e^{-s/8})=o(1).
$$
事实上在 $K^c$ 上用 $\sum w_i d_i\le K_0$，在 $K$ 内用 $d_i\le f_i$。因截面概率不增，$|Z_i|\ge z(s)$ 处它至多是 $\Pr(K\mid W_i\ge s_i)$ 除以 $\Pr(W_i<s\mid W_i\ge s_i)$，得到第二项。

对余下任意子集再作选择，将其余 $\lambda_i$ 暂置零，记 $\beta=\sum\lambda_i$。若没有留下下标则以下结论显然。否则分段至少覆盖到 $7s/8$。记 $a_*$ 为首个不小于 $s/3$ 的分点，$a_*\sim s/3$。在 $[s/3,2s/3]$ 里的所有完整段上，所选下标都属于 $R_0$。这些段的总长为 $s/3-o(s)$。

## 3　积分损失

写 $B_a^\lambda,C_a^\lambda$ 为以所选权重计算的第 482 篇函数。固定第 486 篇的辅助均匀数，记 $D_a$ 为本段两次检查后仍继续的区域，$p_a=\Pr_Y(D_a)$。令 $Q$ 是替换程序的总拒绝概率。486 式 (1)–(2) 及假设给出 $kQ\to1$。故该篇正序积分中，所有更新时非负积分损失之和取平均后趋零。保留完整段及所选权重，得
$$
 \sum_{[a,b)}\mathbb E_{\rm aux}\mathbb E_Y
    [\mathbf1_{D_a}(B_a^\lambda-B_b^\lambda)]=o(1),
 \qquad \mathbb E_{\rm aux}p_a\ge1-1/h_--o(1). \tag{3}
$$
此处用 [393 式 (2)](../390-397/393-moving-noise.md) 逐项保证非负。每段都有固定正比例的辅助数取值使 $p_a\ge p_0=(1-1/h_-)/2$。

若沿子列有 $\mathbb E(C_{a_*}^\lambda-h_+)_+\ge c>0$，则每个 $D_a\subseteq\{C_{a_*}^\lambda<h_+\}$，因第 486 篇保留了首个相关分点的第一项检查。由 [Royen 高斯相关不等式](https://arxiv.org/pdf/1512.08776#page=1) 对两个中心对称凸集的比较及层集积分，
$$
 \mathbb E[\mathbf1_{D_a} B_a^\lambda]
 \le\mathbb E[\mathbf1_{D_a}\min(C_{a_*}^\lambda,h_+)]
 \le p_a(\beta-c+o(1)).
$$
第一步由 393 式 (2) 先退到 $a_*$，第二步利用 482 式 (1) 的延长误差。开凸集可从内部用闭凸集逼近。

取 $p_a\ge p_0$。固定本段 $p=p(a)$，置 $X_i=p Z_i+\sqrt{1-p^2}N_i$，其中 $N_i$ 为独立标准正态。记
$$
 q_i^*(x)=\Pr(D_a\mid X_i=x),\qquad
 g_i(t)=\Pr(D_a\mid |X_i|\ge z(t)).
$$
对 $a\le t\le b$，$\sum_i\lambda_i(p_a-g_i(t))\ge c p_0/2$。由 [398 式 (2)](../398-405/398-retained-labels.md) 取 $\theta=3/4$，对每个 $t$ 除去总 $\lambda$ 质量小于 $c p_0/4$ 的下标后，$q_i^*(z(t))\ge c_1>0$。该篇第 4 节的证明允许任意 $w_i$，只需 $\sum w_i\le1$ 及本篇第 1 节的条件。对其余下标，
$$
 -g_i'(t)=q_i^*(z(t))-g_i(t)
 \ge c_2(p_a-g_i(t))/s .
$$
确实 $q_i^*$ 偶且对数凹，$q_i^*(0)\ge p_a$，$z(t+1)\ge (1+c_3/s)z(t)$。将对数弦线向右外推，在指数尾中取 $t+1$ 以外的质量 $e^{-1}$，得到 $q_i^*(z(t))-g_i(t)\ge c_4(p_a-q_i^*(z(t)))/s$，移项即得上式，详见 [435 第 4 节](../428-438/435-weight-necessity.md)。

逐项求和并积分，再用 $p(b)\ge p(a)$，所选积分损失至少为 $c_5(b-a)/s$。按辅助数平均后在所有完整段求和，与 (3) 矛盾。因此 $\mathbb E(C_{a_*}^\lambda-h_+)_+\to0$。由 [400 第 2 节](../398-405/400-early-counts.md) 基于 [Ehrhard–Borell 不等式](https://arxiv.org/pdf/1709.00061#page=2) 的非负凸函数引理及延长误差，
$$
 \mathbb E|B_{a_*}^\lambda-\beta|\to0 .\tag{4}
$$

## 4　读出平方和

在第 2 节保留 $u'_i\le M$ 的部分，其中 $M$ 固定。写 $X=Y^\top D Y-\operatorname{tr}D$。按 [435 第 5 节](../428-438/435-weight-necessity.md)，
$$
 \mathbb E[B_{a_*}^\lambda X]
 =p(a_*)^2 z(a_*)R(z(a_*))\sum_i\lambda_i u'_i/s,\qquad
 \mathbb E[B_{a_*}^\lambda X^2]\le C(1+M)^2 .
$$
给定 $X_i=x$，该二次型的条件均值为 $p^2(u'_i/s)(x^2-1)$，条件方差至多 $2+4x^2 u'_i/s$，由正交分解和 $\|D\|_{\rm op}\le1$。在 $|X_i|\ge z(a_*)$ 上二次和四次矩分别为 $O(s),O(s^2)$，即得以上两式。用 $\mathbb E X=0$ 和 (4)，
$$
 |\mathbb E[B_{a_*}^\lambda X]|^2\le
 \mathbb E|B_{a_*}^\lambda-\beta|\ \mathbb E[(B_{a_*}^\lambda+\beta)X^2]\to0 .
$$
因 $p(a_*)\to1,\ z(a_*)^2\ge a_*$，得 $\sum_i\lambda_i u'_i\to0$。用 (2) 加回所有删除并令 $M\to\infty$。取 $D$ 与最初的 $\sum_i\lambda_i a_i a_i^\top$ 成正比，零矩阵时结论直接成立，得 (1)。
