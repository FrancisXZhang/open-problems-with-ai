# 606　一般猜想等价于一列稀疏正定表上的渐近下界

2026-12-14。解析证明草稿，待独立复核。本篇只用 [39](../001-050/39-independent.md) 和 [603](603-random-mapping.md) 至 [605](605-level-transfer.md)。结论是最坏比值的精确归约。尚未证明归约后所需的下界。

## 1　固定一套与未知反例无关的参数

记
$$
 b_*=\inf_{k\ge1,\ R,\ 0<\beta<1}
        \frac{1-F_{k,R}(\beta)}{1-\beta},
$$
其中 $F_{k,R}$ 表示原题的 $k$ 个等权检验。由独立表 $b_*\le1$。原猜想等价于 $b_*=1$。

对充分大的整数 $m$，令
$$
 n=\left\lceil(\log_2 m)^{1/4}\right\rceil,\qquad
 h=\lceil\sqrt m\rceil,\qquad
 \delta_m=n/h,\qquad \alpha_m=1-\delta_m .
$$
下列规则定义有限个 $m$ 阶正定相关阵，集合记为 $\mathcal R_m$。先放入单位阵。再取每一组参数

* $1\le k\le n$，$\theta\in\{1/n,2/n,\ldots,(n-1)/n\}$；
* $k$ 阶正定相关阵 $R$，每个元素是 $1/n$ 的整数倍。

计算
$$
 r=\left\lfloor\frac{\theta}{1-\theta}\,
                   \frac{\delta_m m}{k\alpha_m}\right\rfloor,\quad
 K=kr,\qquad N=m-K.
$$
只保留 $r\ge1$、$K<m$ 的项。记 $J_r$ 为 $r$ 阶全 1 矩阵。放入
$$
 \boxed{\qquad
 R_m=\left[(1-1/n)(R\otimes J_r)+(1/n)I_K\right]\oplus I_N .
 \qquad} \tag{1}
$$
即每个原检验有 $r$ 份带独立噪声的复制项，另有 $N$ 个相互独立且独立于它们的检验。全部 $m$ 个检验都用同一个质量 $\alpha_m/m$。

**定理。** 有
$$
 \boxed{\qquad
 \lim_{m\to\infty}\ \min_{R_m\in\mathcal R_m}
     \frac{1-F_{m,R_m}(\alpha_m)}{\delta_m}=b_* .
 \qquad} \tag{2}
$$
特别地，完整的有限维、任意水平、任意半正定相关阵猜想，等价于在 (1) 上证明一致的
$$
 F_{m,R_m}(\alpha_m)\ \le\ \alpha_m+o(\delta_m).
$$
这里需要误差除以 $\delta_m$ 后趋于零。仅有绝对误差趋于零不够。

## 2　证明

左边的每一项都至少为 $b_*$。为给出上界，任取一个固定有限原表 $k,R_0,\beta$，其中 $R_0$ 允许奇异，$0<\beta<1$。可对每个充分大的 $n$ 取网格上的 $\theta_n\to\beta$ 及正定 $R^{(n)}\to R_0$。具体地，先将 $R_0$ 换成 $(1-n^{-1/2})R_0+n^{-1/2}I_k$，再对称地把非对角元舍入到最近的 $1/n$ 倍数。舍入的算子范数误差至多 $(k-1)/(2n)<n^{-1/2}$，故保持正定。

取第 1 节与这组参数对应的 $r,K,N$。因为 $\delta_m m\to\infty$ 而 $\delta_m\to0$，最终 $r\ge1$、$K<m$。写
$$
 t_i=r\alpha_m/m,\quad
 s_a=\alpha_m/m\quad(1\le a\le N),\quad
 D=1-N\alpha_m/m=\delta_m+K\alpha_m/m .
$$
则
$$
 \beta_m=\frac{K\alpha_m/m}{D}\longrightarrow\beta,\qquad
 \frac{\sqrt{\sum_a s_a^2}}{D}\le\frac1{\sqrt m\,\delta_m}\longrightarrow0 .
$$
第一式用 $0\le\theta_n\delta_m/(1-\theta_n)-K\alpha_m/m<k\alpha_m/m=o(\delta_m)$。第二式使用 $\sqrt m\,\delta_m\sim n$。

先不加噪声。相同检验可合并，故可用 [604 式 (4)](604-rooted-forest.md)，得到新表的接受概率除以 $\delta_m$ 与
$$
 B_m=\frac{1-F_{k,R^{(n)}}(\beta_m)}{1-\beta_m}
$$
的差趋于零。此处 $k$ 始终是固定原表的大小。再按 [605 式 (2)](605-level-transfer.md) 加入标准差 $\sigma=1/\sqrt n$ 的独立噪声，得到的相关阵正好是 (1)。比值至多增加
$$
 \frac{2k2^{k-1}+\sqrt2}{1-\beta_m}\, n^{-1/6}=o(1).
$$
最后 $B_m\to(1-F_{k,R_0}(\beta))/(1-\beta)$。例如可将各高斯向量用相关阵的半正定平方根和同一标准高斯向量耦合，矩阵平方根连续，极限单项恰等于某个门槛的概率为零。这个理由包括奇异极限。

故 (2) 左侧的上极限至多为任一固定原表的比值。取下确界即得 (2)。没有把固定 $k$ 的误差估计当成对增长的 $k$ 一致的估计。

## 3　这个矩阵族有多大

最小特征值至少为 $1/n$。因为 $\theta/(1-\theta)\le n-1$ 且最终 $\alpha_m\ge1/2$，有
$$
 K\le2n^2\sqrt m,\qquad K(K-1)\le4n^4 m .
$$
故只有 $O(\sqrt{m\log m})$ 个标签可能与其他项相关，非零非对角元共 $O(m\log m)$ 个。无需任意排列标签，因为拒绝概率不随重排改变。需考虑的矩阵个数至多为
$$
 1+n^2(2n+1)^{n(n-1)/2}=\exp(O(n^2\log n))=m^{o(1)} .
$$
这只计不同参数表的数量。一次高维概率积分的计算量和收敛到 $b_*$ 的速度都不由这个数控制。

## 4　若有严格反例，可以再固定噪声下界

若某个固定原表的比值为 $1-\gamma$，$\gamma>0$，则还存在正整数 $C$ 和常数 $\sigma_0\in(0,1)$，使得对所有充分大的 $m$，在水平 $1-C/\lceil\sqrt m\rceil$ 存在正定严格反例，最小特征值至少为 $\sigma_0^2$，至多 $O(\sqrt m)$ 项与其他项相关，非零非对角元至多 $O(m)$ 个。

确实，保留固定 $R_0,\theta=\beta$，将 $\delta_m$ 换成 $C/\lceil\sqrt m\rceil$，仍按第 1 节取整。此时 $\beta_m\to\beta$，而 $\sqrt{\sum s_a^2}/D$ 的上极限至多 $1/C$。先取 $C$ 使 [604 式 (4)](604-rooted-forest.md) 的误差上极限小于 $\gamma/4$，再固定 $\sigma_0>0$ 使 [605 式 (2)](605-level-transfer.md) 的误差上极限小于 $\gamma/4$。新比值的上极限至多为 $1-\gamma/2$。参数 $C,\sigma_0$ 和计数常数可依赖原反例，未断言任意预先给定的一对常数都足够。

这里的平方和控制是全表总量。个别行的平方和仍可为 $\sqrt m$ 量级，最大特征值也可增长，不能直接套用 [300](../297-300/300-row-tradeoff.md) 的逐行结论。
