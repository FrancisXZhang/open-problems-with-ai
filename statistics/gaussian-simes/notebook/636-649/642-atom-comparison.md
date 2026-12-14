# 642　完全重合的一组与邻近试探项，先估计反向变化

2026-12-14。解析证明草稿，待独立复核。本篇和[下一篇](643-atom-gap.md)的前三节先处理有限表，所有估计均允许表的大小无界。目标是在 [641 式 (3)](641-explicit-score.md) 的比较中，把增加在完全重合的一组上的参数与增加在邻近方向上的参数区别开来。

## 1　记号

固定 $A,c>0$、$H=A+c$ 及 $0<a_0\le A$。原表中有一项参数 $a\in[a_0,A]$，记为第 0 项。它可以代表若干个相同的双侧 p 值，因为相同项可合并且到达时间密度按参数相加卷积。其余项编号 $1,\ldots,n$，参数 $a_i>0$，$a+\sum_i a_i\le A$。允许 $n=0$。取联合高斯标准正态
$$
 X,\ W,\ Z_1,\ldots,Z_n,\qquad X\perp W,\qquad
 Z_i=\rho_i X+Q_i,\qquad \rho_i=\mathbb E X Z_i .
$$
于是 $(W,Q_1,\ldots,Q_n)$ 与 $X$ 独立，分量之间可相关，允许奇异。记
$$
 G=2\bar\Phi,\quad p_0=G(|X|),\quad p_i=G(|Z_i|),\quad
 p'=G(|rX+\sigma W|),\quad 0<r<1,\quad \sigma=\sqrt{1-r^2}.
$$
原表的独立随机质量 $V_0,V_i$ 与数据独立，密度分别为 [639](639-two-shares.md) 的 $f_a^H,f_{a_i}^H$。记 $T=V_0+\sum_iV_i$。对固定的新增质量 $s\in(0,1)$ 比较 [640](640-mark-coupling.md) 的整个拒绝指示量 $L_s(p_0)$ 与 $L_s(p')$。全部常数除非特别说明只依赖 $A,c,a_0$，均与相关矩阵和 $n$ 无关。

## 2　一次不利变化必须付出的代价

令 $D$ 表示原表接受。考虑
$$
 E=D\cap\{V_0\le |(1-r)X-\sigma W|\},\qquad
 q=\Pr(E),\quad d=\min\{\log(1/q),1/\sigma\},
$$
$q=0$ 时取 $d=1/\sigma$。若 $L_s(p')=1,L_s(p_0)=0$，则必有 $D$，而且 $p'<p_0$。新成功集合必用新增项，且不含第 0 项，否则换成 $p_0$ 仍成功。若 $V_0\ge p_0-p'$，换成 $p_0$ 再加入第 0 项也会成功。因此由 $G$ 的 Lipschitz 常数小于 1，反向变化必包含在 $E$ 中。

对参数 $b>0$ 的质量有
$$
 \Pr(V_b\le z)\le \exp(Hb-b^2/(2z))\qquad(z>0). \tag{1}
$$
由无漂移反射式及换密度即得。又 $(1-r)X-\sigma W$ 的方差为 $2(1-r)\le2\sigma^2$，故
$$
 q\le e^{HA-a_0^2/(2\sigma^{2/3})}+2e^{-1/(4\sigma^{2/3})}.
$$
因而对足够小的 $\sigma$，有 $c_0\sigma^{-2/3}\le d\le 1/\sigma$，其中 $c_0>0$。

结合 [639 式 (3)](639-two-shares.md)，对 $0<h<A$，
$$
 \frac{\sqrt{2\pi}}{ch}\int_0^1 f_h^H(s)
 \mathbb E\!\left[f_c^H(1-s-T)
   \mathbf1_{\{L_s(p')=1,L_s(p_0)=0\}}\right]ds
 \le C e^{-d/4}. \tag{2}
$$
这是因为有界的余量密度可以提出，剩下只需积分
$C s^{-3/2}\min(s^{2/3},e^{-d})$，在 $s=e^{-3d/2}$ 处分开。这里与 [641](641-explicit-score.md) 一样将非正自变量上的余量密度置零。

## 3　从反向变化得到对正态样本的限制

以下证明存在一个常数 $\gamma>0$，使在 $\sigma$ 足够小时，
$$
 \Pr\left\{\frac{\gamma}{\sigma d}\le |W|\le3\sqrt d,\quad
       \sum_{i=1}^n a_i e^{Q_i^2/64}\le d^{1/6}\right\}
 \ \ge e^{-2d}. \tag{3}
$$
这一步没有要求第 0 项与其余项的相关系数远离 $\pm1$。

若 $d=1/\sigma$，则 $\mathbb E\sum_i a_i e^{Q_i^2/64}\le 2A$。取 $\gamma\le1$，在 $1\le |W|\le 2$ 上扣除超出矩界的概率即可。

若 $d<1/\sigma$，则 $\Pr(E)=e^{-d}$。设 $\pi$ 是给定全部正态数据后 $E$ 关于质量的条件概率。满足 $\pi\ge e^{-2d}$ 且 $|W|\le3\sqrt d$ 的数据有概率至少
$e^{-d}-e^{-2d}-2e^{-9d/2}\ge e^{-2d}$。只看这些数据。由 (1) 必有
$$
 |(1-r)X-\sigma W|\ge a_0^2/(4d+2HA).
$$
另记 $b(t)=a\mathbf1_{\{p_0\le t\}}+\sum_i a_i\mathbf1_{\{p_i\le t\}}$。原表接受要求所有 p 值至多 $t$ 的原项的总质量严格小于 $t$。故再用 (1)，对每个 $0<t\le1$，
$$
 b(t)\le\min(A,\sqrt{(4d+2HA)t}). \tag{4}
$$
特别地 $p_0\ge a_0^2/(4d+2HA)$，$e^{X^2/2}\le1/p_0\le C d$。由 $(1-r)\le\sigma^2$、$d\le1/\sigma$，有 $(1-r)|X|=o(1/d)$，因此 $\sigma|W|\ge\gamma/d$，可取 $\gamma=\min(1,a_0^2/16)$。

最后，利用 $e^{Z_i^2/2}\le1/p_i$、$Q_i^2\le2Z_i^2+2X^2$，
$$
 \sum_i a_i e^{Q_i^2/64}
 \le (C d)^{1/16}\sum_i a_i p_i^{-1/16}\le C' d^{1/8}.
$$
末步用 $\sum_i a_i p_i^{-1/16}\le A+\frac1{16}\int_0^1 b(t)t^{-17/16}dt$，以 $1/d$ 为界用 (4) 分段。$d$ 充分大时得到 (3)。

## 4　正交变换给出概率更大的事件

现在只对 $U=(W,Q_1,\ldots,Q_n)$ 取样。令 $k=4096$，$\theta=1/\sqrt k$。证明在上述同一模型及同一 $d$ 下，
$$
 \boxed{\quad
 \Pr\left\{\frac{\theta\gamma}{\sigma d}\le |W|\le4\sqrt d,\quad
       \sum_i a_i e^{3Q_i^2/8}\le d^{1/4}\right\}
 \ \ge e^{-d/64}.
 \quad} \tag{5}
$$

给定 (3) 左侧事件中的一个 $U$，令 $\widehat U=\theta U+\sqrt{1-\theta^2}\,U'$，其中 $U'$ 独立同分布。给定 $U$ 时，若 $W'$ 与 $W$ 同号且 $|W'|\le2$，则新的 $W$ 分量达到 (5) 的两条界，这部分概率大于 $2/5$。同时由高斯积分
$$
 \mathbb E[e^{3\widehat Q_i^2/8}\mid U]
 \le 2 e^{3\theta^2 Q_i^2/2}\le2 e^{Q_i^2/64}.
$$
这里用到新随机部分的方差至多为 1。由 (3) 和 Markov 不等式，超出 (5) 矩界的条件概率至多 $2d^{-1/12}$。故 $\widehat U$ 满足 (5) 事件的条件概率至少 $1/4$，无须两条条件独立。

取 $k$ 个独立同分布的 $U$，第一个为刚才的输入。对这 $k$ 个副本施加一个第一列全是 $\theta$ 的正交矩阵。因联合高斯且协方差不变，无条件下输出仍是 $k$ 个独立同分布的副本。给定第一个输入时，每个输出的边际分布都如 $\widehat U$。若第一个输入满足 (3) 的事件，符合 (5) 事件的输出数的条件期望至少为 $k/4$，因而至少有 $k/8$ 个符合的条件概率至少为 $1/8$。只在无条件下使用输出独立性。记 (5) 左侧为 $p$，用并集界，
$$
 2^k p^{k/8}\ge e^{-2d}/8,\qquad
 p\ge \exp(-16d/k-8\log 2-8\log(8)/k)\ge e^{-d/64}
$$
对所有充分大的 $d$ 成立。至此 (5) 得证。

[下一篇](643-atom-gap.md)在 (5) 中重新独立抽取 $X$，把新生成的 p 值与第 0 项分开，并同时处理其余项的早期成功。
