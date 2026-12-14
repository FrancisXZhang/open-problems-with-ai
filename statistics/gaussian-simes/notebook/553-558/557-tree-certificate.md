# 557　用有限次比较控制整段水平，允许方向偏离参考平面

2026-12-14。充分条件的证明草稿，待独立复核。采用 [553](553-joint-tail.md) 的尾界和 [554](554-pruning.md) 的恒等式。第 3 节用 [556](556-almost-planar.md) 的二元估计，但不要求三项或近等权。具体数据见 [558](558-tree-examples.md)。

## 1　输入和判据

在某个有限维空间中固定一个平面，取其中 $n\ge 3$ 个单位向量 $v_i$，其方向角为 $\theta_i$，直线两两不同。设实际方向 $u_i$ 是同一空间的单位向量，调号后 $\|u_i-v_i\|\le\delta$。写 $X_i=\langle u_i,Y\rangle,\ V_i=\langle v_i,Y\rangle$，$Y$ 为标准高斯向量。取正权重 $w_i$ 合计 1，起始水平 $0<\alpha_0<1$。记
$$
 s_{hr}=|\sin(\theta_h-\theta_r)|,\qquad
 b(D)=z_{\alpha w(D)},\qquad a=z_\alpha,\qquad I=\{1,\ldots,n\}.
$$
固定 $\gamma>0$，若 $\delta=0$ 也可取 $\gamma=0$。以下有限个比较只在 $\alpha=\alpha_0$ 做一次。

对每个根 $j$ 按第 554 篇安排一棵树。到达结点 $(L,U,C)$ 时，如果 $L\ne U$，指定一个待查项 $k\in U\setminus L$。对每一对
$$
 L\subseteq T\subseteq U\setminus\{k\},\qquad
 l\in U\setminus(T\cup\{k\}),
$$
按下表为每个 $r\in I\setminus T$ 定义 $D_r$。若没有这样的配对，此步不需比较。

| 情形 | $D_r$ |
| --- | --- |
| $r=l$ | $U$ |
| $r\notin U$ | 路径上剔除 $r$ 之前的那个 $U$ |
| 其余 | $T\cup\{r\}$ |

**判据。** 对上述每一对，要求能找到不同的 $r,s\notin T$ 及某个 $h\in T$，使
$$
 s_{rs}\big(b(T)-\gamma\big)>
 s_{hs}\big(b(D_r)+\gamma\big)+s_{hr}\big(b(D_s)+\gamma\big). \tag{1}
$$
允许三个指标随结点及配对改变。两个分支都需递归检查。树一旦选定，对所有水平使用同样的分支规则。

## 2　为什么整段有效

记 $g=2\phi$，$\mathcal R=g/G$。同一 $\alpha$ 下，
$$
 -\frac{d}{d\alpha}b(D)
 =\frac{w(D)}{g(b(D))}=\frac{1}{\alpha\mathcal R(b(D))}
$$
随 $w(D)$ 严格递增，因为正态风险率 $\mathcal R$ 严格递增。两个 $D_r,D_s$ 均严格包含 $T$。由正弦加法公式 $s_{rs}\le s_{hs}+s_{hr}$，故 (1) 左减右随 $\alpha$ 增大而增大。起点通过即覆盖 $\alpha_0\le\alpha<1$。

现在令 $T$ 为实际最大成功集。假设 $j\in T$ 且在这个结点第一次误留 $k$。由 [554](554-pruning.md) 第 4 节，必有表中所需的某个 $l$ 满足 $p_l>\alpha w(U)$。每个 $r\notin T$ 均有 $p_r>\alpha w(D_r)$，三行分别由当前的失败、先前的剔除和 $T$ 的最大性得到。若所有 $|X_i-V_i|\le\gamma$，则
$$
 |V_h|\ge b(T)-\gamma,\quad
 |V_r|< b(D_r)+\gamma,\quad |V_s|< b(D_s)+\gamma.
$$
把 $v_h$ 用 $v_r,v_s$ 展开，得到 $s_{rs}|V_h|\le s_{hs}|V_r|+s_{hr}|V_s|$，与 (1) 矛盾。

因此任何 $B_j$ 都要求某个 $|X_h-V_h|>\gamma$。同时 $T\ne I$，必有某个 $|X_r|<a$。联合这两个条件后只需对 $n^2$ 对指标取并，和树的结点数无关。由于 $\sum_j H_j\le1$，且在对称薄层 $|X_r|<a$ 内对方差至多 $\delta^2$ 的残差可用第 553 篇单项尾界，
$$
 \sum_j E[H_j\mathbf1_{B_j}]
 \le n^2(1-\alpha)G(\gamma/\delta). \tag{2}
$$
约定 $\delta=0$ 时右端为零。这里允许残差和 $X_r$ 相关，甚至完全相关。

## 3　保留每棵树的第一步

对根 $j$ 及其第一次检查的 $k$，记
$$
 \rho_\pm=|\cos(\theta_j-\theta_k)|\pm2\delta .
$$
按内积差的三角不等式，实际绝对相关 $\rho$ 在此区间。若 $0<\rho_-\le\rho_+<1$，定义
$$
 \begin{aligned}
 A&=z_{\alpha_0},\quad B=z_{\alpha_0(1-w_k)},\quad U_*=z_{w_j},\\
 H&=U_*^2\left(1-\frac{A^2}{1-\rho_+^2}\right)-A^2-B^2,
 &\lambda_\pm&=\frac{\rho_\pm^2}{2(1-\rho_\pm^2)} .
 \end{aligned}
$$
若又有 $H>0$，取
$$
 g_j=\frac{\alpha_0 w_j^2w_k}{1-w_k}\,
      e^{-\lambda_+(A^2+B^2)}(1-e^{-\lambda_- H}).
$$
若任一条件不满足，取 $g_j=0$。

确实，令 $\beta_k=\alpha(1-w_k)$，$h(x)=\Pr(|X_k|<a\mid |X_j|=x)$。由 $t_j=\alpha w_j\le\beta_k$ 和 $h$ 不增，[556](556-almost-planar.md) 式 (4) 给出第一步至少贡献
$$
 \frac{t_j^2w_k}{\beta_k}\big(h(z_{\beta_k})-h(z_{t_j})\big).
$$
沿用该篇第 3 节的正态密度上下界。因为 $a\le A,\ z_{\beta_k}\le B,\ z_{t_j}\ge U_*$，当 $H>0$ 且相关区间合格时，令 $\sigma^2=1-\rho^2,\ \lambda=\rho^2/(2\sigma^2)$，括号内的差除以 $1-\alpha$ 后至少为
$$
 \sigma^{-1}e^{-\lambda(A^2+B^2)}(1-e^{-\lambda H})
 \ge e^{-\lambda_+(A^2+B^2)}(1-e^{-\lambda_- H}).
$$
因此 $G_j\ge (1-\alpha)g_j$，零下界直接由非负性得到。代入第 554 篇式 (2)，得到
$$
 \boxed{\quad\alpha-F\ \ge\
 (1-\alpha)\left(\sum_j g_j-n^2G(\gamma/\delta)\right).\quad} \tag{3}
$$
右侧系数非负时即证所需不等式。对任意正 $\delta$，还可取两两正交且垂直于参考平面的单位向量 $e_i$，令 $u_i=\sqrt{1-\varepsilon^2}\,v_i+\varepsilon e_i$。取充分小的 $\varepsilon>0$ 即给出符合距离限制的正定例子。
