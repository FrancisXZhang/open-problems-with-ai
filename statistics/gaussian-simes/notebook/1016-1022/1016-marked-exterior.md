# 1016　独立外部的两道强制门槛与任意质量分布

2026-12-15。解析证明草稿，待独立复核。目标是计算 [1002](../996-1003/1002-weighted-degree.md) 中每个固定水平下的最佳渐近余量系数。本篇先处理与待比较两项独立的外部，且外部各项相互独立。后文再处理一般有界度图。

## 1　强制两次

令 $t\downarrow0$，外部有 $N$ 个独立均匀 p 值，质量 $t v_k$，$1\le v_k\le C$，$C$ 固定。令 $i_t,j_t\in[1,C]$ 分别趋于 $i,j$。假设
$$
 t(i_t+j_t+\textstyle\sum_k v_k)\le b<1,\qquad
 \nu_t=t\sum_{k=1}^N\delta_{v_k}\ \Rightarrow\ \nu,\qquad
 \Lambda=\int d\nu,\quad \lambda=\int v\,d\nu(v),\quad c=1-\lambda .
$$
这里用有限测度的弱收敛。总水平的极限为 $\lambda$，允许为零。

按 [983](../983-990/983-exterior-window.md) 定义 $Q(x)$。强制质量为 $x$ 时，把满足 $p_k\le x+\sum_{l\in A}t v_l$ 对所有 $k\in A$ 成立的外部集合 $A$ 中的最大质量加到 $x$ 上。可行集对并集封闭，最大集唯一。写
$$
             U_t=Q(ti_t)/t,\qquad W_t=Q(t(i_t+j_t))/t,\qquad V_t=W_t-U_t .
$$
由包含关系 $V_t\ge j_t$。由 [997 式 (1)](../996-1003/997-graph-moments.md) 的加权形式（[1002 第 2 节](../996-1003/1002-weighted-degree.md)），$\sup_t\mathbb E W_t^2<\infty$。

## 2　极限分布

$(U_t,V_t)$ 依分布趋于 $(U,V)$。对任意有界连续函数 $f$，极限期望为
$$
 \sum_{k,l\ge0}\frac c{k!l!}\int
        f(u,v)e^{-\Lambda(u+v)}u^k v^l\frac jv
        \prod_{q=1}^{k+l}\nu(dx_q),\qquad
        u=i+\sum_{q\le k}x_q,\quad v=j+\sum_{k<q\le k+l}x_q . \tag{1}
$$
$k,l$ 是第一次选出的外部代表数与第二次新增数。零重积取 1。

证明。给定这两批互不相交的标签，按 [1008 式 (3)](../1007-1009/1008-all-deletions.md)，在其质量倍数处计算 $u,v$，暂用 $i_t,j_t$ 替代 $i,j$，该选择的概率恰为
$$
      t^{k+l}u^k v^l\frac{j_t}v
      (1-t(u+v))^{N-k-l-1}
      \left[1-t(i_t+j_t+\textstyle\sum_q v_q)\right].
$$
固定 $k,l$，对互异下标的有序选择求和再除以 $k!l!$。改为对 $\nu_t^{\otimes(k+l)}$ 积分，重复下标的额外质量至多 $\binom{k+l}2 t(tN)^{k+l-1}$（$k+l<2$ 时无误差）。计数的是重复标签，即使不同标签质量相同也要分别计入。幂因子在所用紧集上一致趋于 $e^{-\Lambda(u+v)}$。若 $N<k+l$，互异和为空，用相同的连续表达式延拓被积函数即可。有限阶的极限由弱收敛给出。由于 $k+l\le W_t$，二阶矩界使尾部概率一致趋零，故 (1) 总质量为 1。它还给出
$$
     i_t\,\mathbb E[W_t\log(W_t/U_t)]\longrightarrow
     A_{ij}(\nu):= i\,\mathbb E[(U+V)\log((U+V)/U)] . \tag{2}
$$
这里 $U_t\ge1$ 且 $w\log w=o(w^2)$。

## 3　单积分

令
$$
 H(y)=y-\int(1-e^{-v y})\,d\nu(v),\qquad \psi=H^{-1},\qquad y\ge0 .
$$
有 $H(0)=0,\ c\le H'\le1$。式 (1) 的两部分分离，$U,V$ 独立，并且
$$
 \mathbb E e^{-x V}=e^{-j\psi(x)},\qquad
 \mathbb E e^{-x U}=c\psi'(x)e^{-i\psi(x)}\qquad(x\ge0). \tag{3}
$$
验证方法同 [1011 第 1 节](../1010-1015/1011-deletion-transform.md)。固定 $z=\Lambda+x$，取 $F(w)=\int e^{-v(z-w)}d\nu(v)$，在 $w=q F(w)$ 的零点分支对 $e^{jw}$ 作级数展开。乘上 $e^{-jz}$ 后，$q^l$ 的系数正是
$$
             \frac1{l!}\int e^{-z v}j v^{l-1}\prod_{q'=1}^l\nu(dx_{q'}),
             \qquad v=j+\sum_{q'=1}^l x_{q'} .
$$
常数项也符合。$q=1$ 时，$F$ 在 $[0,\Lambda]$ 上是自映射且导数至多 $\lambda<1$，迭代从零起逐系数单调收敛，并在 1 处趋于 $z-\psi(x)$。这给出第一式，含 $\nu=0$。把 $j$ 换成 $i$，对 $x>0$ 求导乘 $-c/i$，再用零点右极限，即得第二式及两者各自的归一化。

由 (3)，$\mathbb E V=j/c$，$U+V$ 的变换为 $c\psi'(x)e^{-(i+j)\psi(x)}$。因此 [1011 第 2 节](../1010-1015/1011-deletion-transform.md) 的对数积分和换元直接给出
$$
 A_{ij}(\nu)=i\left[\frac jc+
     \int_0^\infty e^{-iy}\left(\frac j{H(y)}
                   -\frac{c(1-e^{-jy})}{H(y)^2}\right)dy\right].
$$
全文 $i,j$ 都是正实数。定义所需的双向系数
$$
 \boxed{\quad K_\nu(i,j)=\frac{A_{ij}(\nu)+A_{ji}(\nu)}{ij}
     =\frac2c+\int_0^\infty\left(\frac D H-\frac{c B}{H^2}\right)dy,\quad} \tag{4}
$$
$$
 D=e^{-iy}+e^{-jy},\qquad
 B=e^{-iy}\frac{1-e^{-jy}}j+e^{-jy}\frac{1-e^{-iy}}i .
$$
$H=cy+O(y^2)$，$B=2y+O(y^2)$，两项合并后在零点附近有界。在 $\lambda\le b$、正的质量倍数限制于固定紧区间时，该界及无穷远的指数衰减界一致，故 (4) 连续。以下记 $K_\lambda(i,j)=K_{\lambda\delta_1}(i,j)$，即所有外部质量均取最小单位的情形。
