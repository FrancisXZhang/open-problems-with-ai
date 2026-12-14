# 478　任意高斯相关阵上的晚期越界概率

2026-12-14。解析证明草稿，待独立复核。一般有限双侧高斯 Simes 不等式仍未解决。本组笔记的主要结论是一个带有初始积分的渐近界。

## 1　结论

令 $Y$ 为任意有限维标准高斯向量，$Z_i=\langle a_i,Y\rangle$，其中 $\|a_i\|=1$。有限个正权重 $w_i$ 合计为 1。允许任意正负相关、完全重复及奇异相关阵。写
$$
 \begin{gathered}
 G(x)=2\bar\Phi(x),\quad T(x)=-\log G(x),\quad
 R(x)=T'(x),\quad z=T^{-1},\quad W_i=T(|Z_i|),\\
 r_{ij}=|\langle a_i,a_j\rangle|,\qquad
 q_i(t)=w_i e^t\mathbf1_{\{W_i\ge t\}},\quad
 H_I(t)=\sum_{i\in I}q_i(t),\qquad \beta_I=\sum_{i\in I}w_i .
 \end{gathered}
$$
$x,t\ge0$。全体的计数写成 $H$，$\mathcal M=\sup_{t\ge0} H(t)$。$t$ 大表示所检查的双侧 p 值上限 $e^{-t}$ 小。等权时 $F(\alpha)=\Pr(\mathcal M\ge1/\alpha)$ 正是原猜想的误报概率。

**命题。** 固定 $0<\xi<1$ 及 $1\le H_*<\infty$。对所有上述输入、$1\le h\le H_*$ 和任意中心对称开凸集 $D$，当 $A\to\infty$ 时，一致有
$$
 \boxed{\quad
 h\Pr\{Y\in D,\ \exists t\ge A:H(t)\ge h\}
 \le \mathbb E[\mathbf1_D H((1-\xi)A)]+o(1)
 \le \Pr(D)+o(1) .\quad} \tag{1}
$$
这里的误差是加性的，不需要 $\Pr(D)$ 有正下界。第二步由 [306 第 1 节](../305-309/306-smoothed-maximal.md) 的高斯截面单调性。若 $D$ 为全空间，右侧主项等于 1。对单个固定的有限系统左侧趋零，主张的内容是同一个误差对系统大小、权重和相关结构同时有效。

**推论。** 若
$$
 v=\sum_{i,j}w_iw_j r_{ij}^2\longrightarrow0 ,
$$
则
$$
 \boxed{\qquad
 \sup_{0<\alpha<1}\left(\frac{F(\alpha)}{\alpha}-1\right)_+
 \longrightarrow0 .\qquad} \tag{2}
$$
等权时 $v=\operatorname{tr}(R_{\rm corr}^2)/m^2$，包括对角。例如许多彼此独立的等大组，各组内可以完全相同。只要组数趋于无穷，(2) 的条件就成立。组间独立也可以放宽，只需上述一个平均值趋零。与 [477](../466-477/477-many-simes.md) 的单组推论相比，(2) 也涉及**固定的** 5% 等水平。允许 $F(0.05)$ 从上方趋近 $0.05$，没有确定有限样本的误差符号。

## 2　证明分工

* [479](479-convex-deadline.md) 用一个凸集给每项确定截止时间，并控制过晚项。
* [480](480-future-energy.md) 利用高斯截面内的短位移，控制尚早项的矩阵范数。
* [481](481-opposite-maps.md) 比较两个反向映射的高斯体积，估计尚早项与其余各项的共同贡献。
* [482](482-future-smoothing.md) 把尚早项的计数换成凸函数的上界。
* [483](483-first-partition.md) 对所有分段使用同一个首次越界，再选择段长。只在这一次越界处丢弃截止时间适中的小部分得分。
* [484](484-selected-charge.md) 和 [485](485-height-transfer.md) 把该段的首次越界概率转成带凸集限制的积分。
* [486](486-late-proof.md) 倒序替换、正序积分，证明 (1) 和 (2)。

第 480–482 篇的估计对一段内的所有指定门槛同时成立。第 483 篇对中间一批的估计只针对一次随机选中的门槛。后面使用时必须保留这个区别。
