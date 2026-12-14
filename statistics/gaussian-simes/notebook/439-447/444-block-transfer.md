# 444　从当前一批转到较早的条件积分

2026-12-14。解析推导，待独立复核。用 [431](../428-438/431-last-window.md) 与 [432](../428-438/432-reverse-step.md) 的记录比较。本篇处理变长的区间和可能很大的强邻域。

## 1　要证明的比较

用 [441](441-future-matrix.md) 的区间 $[a,e_0]$ 和未来下标 $R$。当前的 $J$ 与 $R$ 不交，每个 $i\in J$ 满足 $T_i\ge a$。另记
$$
 \epsilon=P^{-1/8},\quad \eta=P^{-1/4},\quad
 k=(1-5\epsilon)h,\quad l=(1-4\epsilon)h,\quad
 \beta=w(J),\quad C=C_{R,a} .
$$
$C$ 是 [442](442-moving-width.md) 的凸函数，本篇用 $C_0,C_1,\ldots$ 表示常数。$u$ 在 $[(1-3\epsilon)h,(1-2\epsilon)h]$ 上独立均匀，各段共用。在本段任取有限递增网格 $t_n$，写
$$
 S_n=e^{t_n}\sum_{i\in J}w_i
 \exp\left[-R(z(t_n))(z(t_n)-|Z_i|)_+/\eta\right],\qquad
 A_*=\{\max_n(S_n+C)\ge u\}.
$$
令 $U(u)$ 为以前各段同形式的事件均未发生，$D_0\subseteq\{C<k\}$ 为固定中心对称开凸集。$\Omega$ 是 $\mathcal M\le h P^{1/2}$ 与所有段的 441 式 (1) 同时成立的交。则
$$
 \boxed{\quad
 \Pr(U(u),D_0,\Omega,A_*)\le
 \mathbb E\left[\mathbf1_{U(u)}\mathbf1_{D_0}
                  \frac{B_{J,a}}{l-C}\right]
       +C_0(\beta\epsilon+a^{-3})/h .
 \quad}\tag{1}
$$
分式仅在 $D_0$ 上使用。

## 2　记录及移动距离

在每个 $S_n+C$ 上用区间 $[u-\eta h,u]$ 的首次达到高度份额 $a_n$。按照 431 第 2 节，固定 $i\in J$ 后，左侧分给它的部分除以 $w_i$，至多为
$$
 \int_{\mathbb R} e^{-y-(-y)_+/\eta}
 \mathbb E_{V,u}\sum_n
 \frac{a_n(Y_{x_n})\mathbf1_{\{Y_{x_n}\in U(u)\cap D_0\cap\Omega\}}}
 {l-C(Y_{x_n})}\,dy,\qquad x_n=z(t_n+y).
$$
未定义的 $x_n$ 略去。$V$ 和 $Y_x$ 取 440 第 1 节的记号。写 $M_0=\mathcal M(V)$，$I_0=1+\log_+(2M_0/h)$。有 $\Pr(M_0>x)\le e/x$，由逐项放大残差到单位方差及 306 式 (4) 得到，零方差项可用额外单位高斯替代。

此处 $(e_0-a)/a\le C_1 P^{-6}$。对 $y\ge-a/2$，431 第 4 节的记录和至多为
$$
 1+C_2 P^{-6} I_0/\eta^2+
 \min(1/\eta,C_2 P^{-6}M_0/(\eta h)) .
$$
其超过 1 的正部期望至多 $C_3P^{-3/4}$，在 $M_0=P$ 切分即可。该论证只用了各段凸函数在 $V$ 处至多为 $2M_0$，由 442 式 (1) 满足。$y<-a/2$ 的贡献在换元前用 $\exp(e_0-a/(2\eta))$ 控制。故去掉 $|y|>P$ 的总误差至多 $C_4 e^{-P}/(\epsilon h)$。

独立取单位指数 $E$ 和标准正态 $N$，置
$$
 r=b z(a+E)+\sigma N,\qquad x_+=z(e_0+P).
$$
$b,\sigma,L$ 取 442 的起点值。在 $E\le P, |N|\le P$ 上有
$$
 0<r\le z(a-P)\le x_n\le x_+,\quad
 x_+-r\le C_5 L/\sqrt a,\quad \log(x_+/r)\le C_6 L/a\le C_7P^{-2}.
$$
这是因为 $(1-b)z(a)\asymp L/\sqrt a$，而 $e_0-a+P+P\sqrt L=o(L)$。额外随机数例外的代价仍为 $O(e^{-P}/(\epsilon h))$。按 432 第 2 节，存在 $x\in[r,x_+]$ 使得 $Y_x\in U(u)\cap D_0$ 而 $Y_r$ 不在其中的概率是 $O(P^{-7/8})$。确实以前得分的截断最大值在 $r$ 处最多高出 $C_7 P^{-2}(h I_0/\eta+2M_0)$，用公共高度 $u$ 的密度与 $M_0>P$ 的尾界。凸集截面晚进入的概率另由 $(x_+-r)\log(2)/x_+$ 控制。

## 3　移动分母时的强邻项

若 $Y_x\in D_0\cap\Omega,\ Y_r\in D_0$，由凸性，
$$
 C(Y_x)-C(Y_r)\le C_8 L
        \sum_{j\in R} w_j g_a(|Z_j(Y_x)|) r_{ij}.
$$
记 $q_j=w_j g_a(|Z_j(Y_x)|)$，总和至多 $C_9\mathcal M(Y_x)$。由 442 式 (4) 混合 441 式 (1)，以及窗口外 $\|M_R(s)\|_{\rm F}\le\mathcal M$，得到
$$
 \left\|\sum_{j\in R}q_j a_j a_j^\top\right\|_{\rm F}
 \le C_{10}\left[(\rho+e^{-cL})\mathcal M(Y_x)+a^{-10p}\right].
$$
因此强邻项的 $q_j$ 总质量至多
$$
 P^2\sum_{j\in R} q_j r_{ij}^2
 = P^2 a_i^\top\left(\sum_{j\in R}q_j a_j a_j^\top\right)a_i
 \le P^2\left\|\sum_{j\in R}q_j a_j a_j^\top\right\|_{\rm F} .
$$
这对任意 $i$ 有效。再加上 $r_{ij}\le\rho$ 的部分，乘 $C_8 L$ 后的贡献至多 $C_{11} h P^{-10}$，因为 $L\rho\le P^{-25}$。

## 4　中间相关按当前批的权重平均

余项可用以下与 $x$ 无关的量控制
$$
 d_i(V)=C_8 L\sum_{j\in R:\ \rho<r_{ij}<1/P}
 w_j g_a(|\langle a_j,V\rangle|+r_{ij}x_+) .
$$
对标准正态 $N'$ 及 $s_0=r_{ij}x_+$，
$$
 \mathbb E g_a(|N'|+s_0)
 \le C_{12}\exp((5/2) a r_{ij}) .
$$
事实上 $g_a$ 在 $u_*=z(a)/b$ 后恒定。对 $s_0\le u\le u_*$，平移的半正态密度至多为原密度的 $\exp(s_0 u_*)$ 倍。对尾部，用 $G(u_*-s_0)/G(u_*)\le\exp(s_0 R(u_*))$。两者都至多为 $\exp((5/2) a r_{ij})$，因为 $x_+ R(u_*)\le(2+o(1))a$。再用 442 式 (4)。投影残差方差至多 1，故由 441 式 (2) 在 $I=J\cup R$ 上得到
$$
 \sum_{i\in J}w_i\mathbb E d_i(V)\le C_{13} L e^{P-a^{1-\lambda}/2} .\tag{2}
$$

## 5　合并

分母均至少 $\epsilon h$，故倒数增加量至多为
$(C_{11}hP^{-10}+d_i(V))/(\epsilon h)^2$。在第 2 节先用 $1/(\epsilon h)$ 界处理记录和超过 1 的部分，剩余份额之和至多 1。这样无需对 $d_i(V)$ 与记录和的乘积取期望。再去掉移动的例外。因为积分核质量为 $1/(1-\eta)$，将此系数换回 1 的代价为 $O(\eta/(\epsilon h))$。结合 (2)，总误差至多 $C_{14}(\beta\epsilon+a^{-3})/h$。

余下是 $Y_r$ 处的条件积分。对任意非负偶函数 $f$，由给定加噪投影在正尾时的正态回归，
$$
 \mathbb E_{V,E,N} f(Y_r)=
 \mathbb E[f(Y)e^a\Pr(|b Z_i+\sigma N'|\ge z(a)\mid Y)] .
$$
正负两尾用整体变号合并。对 $i$ 累加即得 (1) 右侧的主项。
