# 315　固定一条高斯投影，将很大的条件概率移到较早门槛

2026-12-13。证明草稿，待独立复核。使用 [313](313-signed-score.md) 的 $a=1.95$，$b=\sqrt{3/5}$，$h\ge20$，$C_t$ 和 $e_t$。本篇的门槛是连续的，所有凸集的中心均为原点。

## 1　事件与截面

令 $Y$ 为任意有限维标准正态，$u_j$ 为同一空间中长度至多 1 的向量。取独立于 $Y$ 的标准正态 $N$，置
$$
 X_j=\langle u_j,Y\rangle+\sqrt{1-\|u_j\|^2}\,N .
$$
指标只需各自的条件边际分布。权重 $w_j>0$ 合计 1。记
$$
 M_t(Y)=\sum_j w_j\mathbb E[C_t(X_j)\mid Y],\quad
 E_s=\{\exists t\in[a,s]:M_t(Y)\ge h-e_t\},\quad K_s=E_s^c.
$$
$K_s$ 开、凸且中心对称，由 $M_t$ 关于 $Y$ 的偶凸性及紧时间区间上的联合连续性可得。固定 $i$，写
$$
 q_{i,s}(x)=\Pr(E_s\mid X_i=x)=\Pr(Y_0+xu_i\notin K_s),
 \qquad Y_0\sim N(0,I-u_i u_i^\top).
$$
采用右端定义所有 $x$ 上的版本。$1-q_{i,s}$ 是偶且对数凹的函数。即使协方差退化，也可将 $Y_0$ 写成标准高斯的线性像，再对底层高斯用 Prékopa 定理。故 $q_{i,s}$ 在正半轴不减。

**目标。** 置 $T=5.6$，$\gamma=0.34$，$\lambda=0.90$。则对每个 $s\ge T$，
$$
 \boxed{\quad q_{i,s}(\gamma s)>0.80\quad\Longrightarrow\quad
 q_{i,\lambda s}(\lambda s)\ge0.14 .\quad} \tag{1}
$$

## 2　不同起始门槛的停止比较

以下两处都使用同一个积分事实。令 $Z$ 为中心高斯向量，$D$ 是中心对称凸集。令 $L_j$ 是 $Z$ 与额外独立标准正态的线性组合，方差至多 1。设 $r_j(t)\ge a$ 连续不减，$c_j\ge0$。定义
$$
 W_t(Z)=\sum_j c_j\,\mathbb E[C_{r_j(t)}(L_j)\mid Z].
$$
对 $t_1\le t_2$ 及 $l>0$，
$$
 \Pr\{Z\in D,\ \sup_{t_1\le t\le t_2}W_t(Z)\ge l\}
 \le l^{-1}\mathbb E[\mathbf1_D W_{t_1}(Z)]. \tag{2}
$$
确实，在任意中心对称凸集上，单项积分随其参数不增。若方差正，给定 $L_j$ 后的截面概率是偶且在正半轴不增的乘子，故用 313 式 (6)。零方差时直接用 $C_t(0)$。每个 $W_t$ 是关于 $Z$ 的非负偶凸函数，故从 $D$ 开始，首次过线即保留得分的有限网格积分比较适用，详见 [310 第 2 节](../310-312/310-restricted-ranks.md)。再用稠密网格及从下方逼近的门槛得到 (2)。特别地，由 [313 式 (1)](313-signed-score.md) 和 $e_a<0.01$，在 $D$ 为全空间、$W_t=M_t$ 时，
$$
 \Pr(E_s)\le (1+D_a)/(h-0.01)<0.051 . \tag{3}
$$

## 3　两个反向平移与较晚过线

固定 $s\ge T$，在 $Y_0$ 空间取
$$
 D=\{y:y+\lambda s u_i\in K_{\lambda s},\quad y-\lambda s u_i\in K_{\lambda s}\}.
$$
$D$ 是中心对称凸集。其补集概率至多为 $2q_{i,\lambda s}(\lambda s)$。由凸性，若 $Y_0\in D$，则 $Y_0+\gamma s u_i\in K_{\lambda s}$，因此只需考虑 $t\in[\lambda s,s]$。

令 $r_j=|\langle u_i,u_j\rangle|$。用额外的独立标准正态 $N'$ 定义
$$
 L_j=\langle u_j,Y_0\rangle+\sqrt{1-\|u_j\|^2}\,N',\qquad
 \operatorname{Var}(L_j)=1-r_j^2.
$$
这里 $N'$ 重新积分给出 $M_t$ 的定义，未对最初的 $N$ 给定 $X_i$ 后的条件分布作独立性假设。令
$$
 z_j=b\gamma s r_j,\qquad
 A_j=G(s-z_j)/G(s),\qquad
 B_j=G(\lambda s(1-br_j))/G(\lambda s).
$$
因为 $L(v)$ 不减，任意 $|v|\le\gamma s r_j$ 均有
$$
 C_t(x+v)\le\frac{G(t-z_j)}{G(t)}C_{t-z_j}(x)\le A_j C_{t-z_j}(x). \tag{4}
$$
最后一步用 $R$ 递增。所有 $t-z_j\ge(\lambda-b\gamma)T>a$。把 (4) 对 $N'$ 积分，再对 $j$ 求和，得到一个在 $Y_0$ 上的偶凸上界，其各项的起始门槛可以不同。记
$$
 m_j=\mathbb E[\mathbf1_D(Y_0) C_{\lambda s-z_j}(L_j)] .
$$
由 (2)，在 $D$ 内移至 $\gamma s$ 后过线的无条件概率至多为 $\sum_j w_j A_jm_j/(h-0.01)$。

## 4　同一较早门槛给出的两个矩界

由 $C_t$ 非负、偶凸且 $L_j$ 方差不超过 1，各项 $m_j$ 至多为 $1+D_{\lambda s-z_j}$，所以
$$
 \sum_j w_j m_j\le 1.014 .
$$
另一方面，有逐点不等式
$$
 C_{\lambda s}(x+\lambda s r_j)+C_{\lambda s}(x-\lambda s r_j)
 \ge B_j C_{\lambda s(1-br_j)}(x). \tag{5}
$$
因为正负两边各保留一项，恰好得到右边。两个平移方向同时使用，故相关的正负号不影响此式。

这里起始门槛可能低于 $a$。313 对 $C_t$ 的定义及式 (6) 的证明对每个 $t>0$ 仍成立。具体地，$\dot D_t\le0$ 由尾比单调性直接得到，$\dot C_t(0)<0$ 和 $\partial_t\log(\partial_x C_t)$ 的符号论证只需 $t>0$。由于
$$
 0<\lambda s(1-br_j)\le\lambda s-z_j ,
$$
对 $D$ 上的单项积分，可把 (5) 右边的 $C$ 的参数增大至 $\lambda s-z_j$ 而不增大积分。左边在 $D$ 上对 $N'$ 取平均再按 $w_j$ 相加，至多为 $2h$，由 $D$ 的定义即知。因此
$$
 \sum_j w_j B_j m_j\le 2h . \tag{6}
$$

最后证明 $A_j\le B_j^{5/8}$。$r=r_j>0$ 时，对 $\log A_j,\log B_j$ 分别积分 $R(x)\le x+1/x$ 和 $R(x)\ge x$，得
$$
 \frac{\log A_j}{\log B_j}
 \le \frac{\gamma}{\lambda^2}
 \frac{1-b\gamma r/2+1/(s^2(1-b\gamma r))}{1-br/2}
 \le\frac{\gamma}{\lambda^2}
 \frac{1-b\gamma/2+1/(T^2(1-b\gamma))}{1-b/2}
 <5/8 .
$$
中间一步将分子分成两项，各自除以分母后随 $r$ 不减。$r=0$ 时 $A_j=B_j=1$。用 Hölder 不等式合并两个矩界，得到
$$
 \frac{\sum_j w_j A_jm_j}{h-0.01}
 \le\frac{1.014^{3/8}(2h)^{5/8}}{h-0.01}<0.51 .
$$
最后的上界在 $h\ge20$ 递减。[区间复算](../results/shift-checks.txt)核对 $5/8$ 及 $0.51$ 的常数。综上，
$$
 q_{i,s}(\gamma s)\le2q_{i,\lambda s}(\lambda s)+0.51 .
$$
因 $2(0.14)+0.51<0.80$，得到 (1)。
