# 578　在中心区间条件化，得到固定水平的低维问题

2026-12-14。证明草稿。沿用 [577](577-discrete-merge.md) 的记号。先合并绝对相关为 1 的方向。以下有至少两组，$w_i$ 为第 $i$ 组的权重。

## 1　门槛的平方

对任意 $0<\alpha,q<1$，
$$
 z_{\alpha q}^2\ge z_\alpha^2+z_q^2 . \tag{1}
$$
事实上令 $h(s)=-\log G(\sqrt s)$。在 $s=t^2>0$ 有
$$
 h'(s)=\frac{g(t)}{2tG(t)},\qquad
 \frac{tG(t)}{g(t)}
 =\int_0^\infty e^{-v-v^2/(2t^2)}\,dv .
$$
积分随 $t$ 递增，故 $h$ 凹。由 $h(0)=0$ 得 $h(x+y)\le h(x)+h(y)$，取 $x=z_\alpha^2,y=z_q^2$ 即得 (1)。

## 2　不随原水平移动的剩余门槛

写 $a=z_\alpha$，$\delta=1-\alpha$，$E_i=\{|Z_i|<a\}$。每个 $E_i$ 的概率为 $\delta$。令
$$
 \rho_{ij}=E[Z_iZ_j],\qquad s_{ij}=\sqrt{1-\rho_{ij}^2},\qquad
 W_j^{(i)}=\frac{Z_j-\rho_{ij}Z_i}{s_{ij}}\quad(j\ne i).
$$
这些分母严格为正。残差向量独立于 $Z_i$，边际标准正态，允许彼此完全相关。记 $B_i$ 为残差拒绝事件，即存在非空 $S$ 不含 $i$ 使每个 $j\in S$ 满足 $|W_j^{(i)}|\ge z_{w(S)}$。记 $A$ 为原模型接受事件。

在 $E_i$ 上原拒绝事件必蕴含 $B_i$。事实上，成功集不能包含第 $i$ 组。给定 $Z_i=v$，对其他每项有
$$
 |Z_j|\le \sqrt{v^2+(W_j^{(i)})^2}.
$$
若 $|v|<a$ 且 $|Z_j|\ge z_{\alpha q}$，则由 (1) 得 $|W_j^{(i)}|\ge z_q$。这个蕴含对每个门槛都成立。

对 $m$ 个等权项，第 $i$ 组含 $n_i$ 份。将残差按原重数展开，剩下 $n=m-n_i$ 项。残差的第 $k$ 个门槛始终是 $k/m$，所以 $B_i$ 正好是 **$n$ 项、水平 $n/m$** 的普通等权 Simes 事件。这个水平与 $\alpha$ 无关。即使同一方向有几份，也允许逐份使用上面的门槛蕴含。

## 3　接受概率的下界

定义
$$
 D_i=1-w_i-\Pr(B_i),\qquad
 \eta_i=\Pr(B_i\cap A\mid E_i).
$$
前者是低维余量，后者记录残差拒绝而原模型接受的概率。独立性和事件包含给出精确等式
$$
 \Pr(A\mid E_i)=w_i+D_i+\eta_i .
$$
对 $\bigcup_i(A\cap E_i)$ 作两项容斥下界，有
$$
 \boxed{\quad
 \frac{\alpha-F}{1-\alpha}
 \ \ge\ \sum_i(D_i+\eta_i)-\delta\sum_{i<j}\frac1{s_{ij}} .
 \quad} \tag{2}
$$
的确，给定 $Z_i$ 后，$Z_j$ 落入 $(-a,a)$ 的概率在条件均值为零时最大，至多为 $1-G(a/s_{ij})\le\delta/s_{ij}$，末步用 $g$ 在正半轴递减。乘以 $\Pr(E_i)=\delta$ 即可。实际上接受必有至少一项 $p_i>\alpha$，所以并集恰好为 $A$。

还可把某个指定的 $W_j^{(i)}$ 换成 $\lambda W_j^{(i)}$，$0<\lambda<1$。只要对每个相关门槛 $q=w(S)$ 有
$$
 s_{ij}z_q/\lambda+|\rho_{ij}|a\le z_{\alpha q}, \tag{3}
$$
在 $E_i$ 上原拒绝仍蕴含替换后的残差拒绝。因此 $D_i+\eta_i$ 至少为 $1-w_i$ 减替换后的拒绝概率。若 $j$ 有多份副本，只缩小其中一份也适用。

式 (2) 留下两件事。低维不等式本身只能给出 $D_i\ge0$。当不同中心区间同时命中时，还须找到足以支付最后一项的正余量。[579](579-fixed-levels.md)给出对固定项数的条件性推论，[580](580-four-high.md)从四项开始算出一个明确区间。
