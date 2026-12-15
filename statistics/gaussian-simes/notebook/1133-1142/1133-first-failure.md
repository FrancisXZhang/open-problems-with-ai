# 1133　移动门槛下，第一次失效之前的分摊积分

2026-12-15。解析证明草稿，待独立复核。本篇是一个确定性引理。它用于水平趋于 1、小组权重同时趋零时的过渡区。为沿轨迹比较，将小组中某一个成员的数值固定在中心区间内，而其余成员随大组代表一起变化。

## 1　积分引理

令 $a>0$，$z:[0,1]\to[a,\infty)$ 连续严格递增，$z(0)=a$。取正权重 $\omega_j$ 合计为 1，有限条连续实值路径 $Y_j(T)$，$0\le T\le1$。设某个 $i$ 满足
$$
       |Y_i(T)|<a\quad (0\le T\le1),
$$
并且对任意 $0\le m\le T\le1,\ T-m\le t\le T$ 有
$$
       |Y_j(T)-Y_j(t)|\le z(m)-a\quad\text{对每个 } j .              \tag{1}
$$
定义
$$
 \begin{aligned}
 M_m(T)&=\sum_j\omega_j\mathbf1_{\{|Y_j(T)|<z(m)\}},\qquad M(T)=M_0(T),\\
 \mathcal G&=\{T:\ M_m(T)>m\text{ 对所有 }0\le m\le T\}.
 \end{aligned}
$$
则
$$
             \boxed{\quad\int_{\mathcal G}\frac{dT}{M(T)}\ge1.\quad} \tag{2}
$$

**证明。** $T=1$ 一定不属于 $\mathcal G$。坏点 $(T,m)$ 满足 $0\le m\le T\le1,\ M_m(T)\le m$。由于严格不等号的指示函数下半连续，这个集合闭，故最小的失效时刻 $T_*$ 存在。任取一个对应的 $m_*$，必有 $T_*\ge m_*\ge\omega_i>0$。对于 $T_*-m_*\le t<T_*$，在 $t$ 处落在 $(-a,a)$ 内的任何标签，根据 (1)，在 $T_*$ 处仍在 $(-z(m_*),z(m_*))$ 内。因此
$$
      t\in\mathcal G,\qquad
      0<\omega_i\le M(t)\le M_{m_*}(T_*)\le m_* .
$$
这个区间本身就给出 (2)。无需 $\mathcal G$ 为单一区间。

## 2　积分权重有变化时

写 $Q(T)=\mathbf1_{\mathcal G}(T)/M(T)$。若 $f$ 是有界非负可测函数，由 (2)，
$$
  \int_0^1 Q(T)f(T)\,dT
  \ge\int_0^1 f(T)\,dT
       -(\sup f-\inf f)\,|\mathcal G^c| .                            \tag{3}
$$
因为 $\int(Q-1)\inf f\ge0$，而 $Q\ge1$ 在 $\mathcal G$ 上成立。在 $[0,1]$ 中的长度 $|\mathcal G^c|$ 又有上界
$$
       |\mathcal G^c|\le\sum_j\omega_j
                 \mathbf1_{\{\max_{0\le T\le1}|Y_j(T)|\ge a\}}.      \tag{4}
$$
事实上若 $T$ 失效，则 $M(T)\le T$，故 $1-T$ 至多是右侧。

一个后面会用的变化是，有时还需要排除沿路径出现的其他拒绝机制。若 $B$ 表示某种例外在整条路径上至少出现一次，可直接舍去该路径。对不在 $B$ 中的路径仍用 (3)，故下界再减去 $(\sup f)\mathbf1_B$ 一定足够。这一步不需要一个对 $1/M$ 的统一上界。若只在部分点舍去，直接估计丢失的带权积分可能出现 $1/\omega_i$。

## 3　为什么它给出不拒绝概率

设大组内各项几乎必然相同，记代表为 $X$。小组总权重 $w$，$0<w<1$。写
$$
  \alpha=G(a),\qquad \beta=\alpha w=G(b),\qquad
  t_0=\alpha-\beta=G(c),\qquad z(T)=G^{-1}(\alpha-\beta T).
$$
这里 $G=2\bar\Phi$。在 $a\le|X|\le c$ 中用 $|X|=z(T)$ 作变量，$T$ 带测度 $\beta\,dT$。任一使用大组的成功集可补全大组。若其舍弃小组的归一化权重为 $m$，则必须 $m\le T$ 且 $M_m(T)\le m$。所以 $\mathcal G$ 排除一切使用大组的成功集。这是单向蕴含，足以用于下界。

对每个样本，若 $T\in\mathcal G$，则 $M(T)>0$，可将此样本按
$$
          \frac{\omega_i\mathbf1_{\{|Y_i|<a\}}}{M(T)}
$$
分给各个小组成员，份额和恰为 1。逐行固定 $Y_i=s\in(-a,a)$ 及高斯投影残差后，只需用 (3) 计算相应轨迹的积分。这样每行都有一个始终留在中心区间的标签。不同的行可以使用不同轨迹，求和时按各自实际条件密度积分。小组单独成功仍需另作处理。
