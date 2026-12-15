# 1054　只在第四项不入选的区域计算边界

2026-12-15。解析证明草稿，待独立复核。继续 [1049](1049-member-perimeter.md) 的正向入选事件与高斯周长。

## 1　条带内部的高斯周长

设 $\gamma$ 为任意有限维标准高斯测度。$C$ 是单位投影落在开区间 $(a_1,a_2)$ 内的条带，$M=\gamma(C)>0$。$E$ 是有限个多面体的并，其边界面与条带的两个边界面没有正面积的重合。只在条带内部计算 $E$ 的边界面上的高斯密度积分，记为 $\mathcal P_C(E)$。则
$$
                 \mathcal P_C(E)\ge M I(\gamma(E\cap C)/M),
              \qquad I(q)=\phi(\Phi^{-1}(q)). \tag{1}
$$

先沿条带法向量取第一坐标，用映射
$$
   T(u)=\Phi^{-1}\big(\Phi(a_1)+M\Phi(u)\big)
$$
替换第一坐标，其余不动，记全映射为 $T_*$。它把 $\gamma$ 推到条件测度 $\gamma(\cdot\mid C)$。由 $I$ 凹，
$$
 I\left(M\Phi(u)+(1-M)\frac{\Phi(a_1)}{1-M}\right)\ge M I(\Phi(u))
$$
故 $0<T'(u)\le1$。$M=1$ 时直接用恒等映射。

为说明周长的处理，先对取值于 $[0,1]$ 的有界 Lipschitz 函数 $f$ 使用
$$
 I\left(\int f\,d\gamma\right)\le\int I(f)\,d\gamma+\int|\nabla f|\,d\gamma. \tag{2}
$$
证明与 1049 第 2 节一致。用 $f_\epsilon=\epsilon+(1-2\epsilon)f$，把那里的面通量估计换成
$\int|\nabla P_s f_\epsilon|d\gamma\le e^{-s}\int|\nabla f|d\gamma$。
这是对平移的 Lipschitz 函数取差商再用有界收敛得到的，几乎处处的导数足够，随后用标准高斯的平稳性。时间导数和 $I''$ 的公式保持，积分并令 $\epsilon\downarrow0$ 即得 (2)。

可令 $E$ 包含全部边界，删去没有内部的多余片。取 $f_\delta(y)=[1-\operatorname{dist}(y,E)/\delta]_+$。对 $f_\delta\circ T_*$ 使用 (2)，其梯度积分至多为
$$
  \frac1{M\delta}\gamma\{y\in C:0<\operatorname{dist}(y,E)<\delta\}.
$$
因为 $T_*$ 是收缩，内点和距离大于 $\delta$ 的点上函数局部为常数。对有限个多面体，右侧在 $\delta\downarrow0$ 时上极限至多为 $\mathcal P_C(E)/M$。具体地，在每个外面沿法线向外扫过厚度 $\delta$，各个低维交界的 $\delta$ 邻域的高斯质量为 $O(\delta^2)$，这由投影到其仿射包的法空间可见。沿面法线的积分除以 $\delta$ 后由有界收敛给出面面积的高斯加权值。无界面上可用面内坐标的高斯函数作包络。条带指示函数在几乎每个面点连续。由 $I(f_\delta)\to0$ 和有界收敛，得到 (1)。一维情形按各端点计算，无低维交界项。

若 $\gamma(E),\,1-\gamma(E)$ 都至少为 $\bar\Phi(d)$，$d\ge0$，且 $\gamma(C^c)\le B$，则
$$
           \mathcal P_C(E)\ge
                   \phi(d)\left[1-\frac{B}{\bar\Phi(d)}\right]_+. \tag{3}
$$
设实际删去质量为 $\beta=1-M$，当 $B<q=\bar\Phi(d)$，条件下两侧概率都至少为 $(q-\beta)/M\le q$。用 $I$ 的对称性、凹性和 $I(0)=0$，将 (1) 放宽到 $(1-\beta/q)I(q)$ 即可。

## 2　对一个检验的两个强相关伙伴使用

回到四个等权检验，$R$ 正定，$t=\alpha/4,\ 0<\alpha\le1/20$。令 $b=l_2,\ d=l_3,\ z=l_4$。固定 $i$，其余三项按 [1049](1049-member-perimeter.md) 调号后的相关为
$$
    r\ge s\ge0.6,\qquad 0\le w<1 .
$$
这里只要求前两项有给定顺序，不要求 $w\le s$。把它们分别称为第一、第二伙伴和外项。以下周长只分给第二伙伴。

给定 $Z_i=x$，令 $C$ 是外项绝对值小于 $z$ 的条带。在 $C$ 内，外项不会入选。定义 $E$ 为完全去掉外项、保留每项质量 $t$、强制 $i$ 后，第二伙伴正向入选的残差事件。$E$ 在整个空间上满足
$$
  \{Y_s\ge b\}\subseteq E\subseteq\{Y_s\ge d\} ,
$$
$Y_s$ 是此伙伴的正态值。它只需要前两位伙伴的残差，因正定性，其切换面不与条带边界重合。在 $C$ 内它与原四项的正向入选事件相同。设
$$
  D_s(x)=\frac{\max(b-sx,sx-d)}{\sqrt{1-s^2}},\qquad
  B_w(x)=\bar\Phi\!\left(\frac{z-wx}{\sqrt{1-w^2}}\right)
              +\bar\Phi\!\left(\frac{z+wx}{\sqrt{1-w^2}}\right).
$$
因此可用 (3)，取 $d$ 参数为 $D_s(x)$，$B=B_w(x)$。

设 $v_s=s/\sqrt{1-s^2}$。在 $C$ 内，触发切换的正面每单位高斯周长足以支付
$$
          v_s J_3(x),\qquad J_3(x)=\min(A_1-A_2,A_2-A_3),
$$
因为触发者必为两个伙伴之一，速度至少为 $v_s$，且总数至多 3。条带之外的正面均可忽略。只计入条带内部的边界，没有在条带本身的边界上分配，故不需要用外项支付周长。两个伙伴负面需支付原有负项及可能的额外分配，各自扣除量以 $t^2$ 为单位至多为 $0.012$。这里须重算分配成本。与 [1052 式 (1)](1052-four-core.md) 不同，条带内使用 $J_3$，只有 $k=3$ 的负面可能额外分配，且至多分给一个标签。用 $p=G(x)/(2t)$，有
$$
  \int_0^1 J_3\,dp/p=\int_0^1\min(1/3,1/p-1)\,dp=\log(4/3).
$$
换成 $p=G(x)/(3t)$ 时同一积分不变，因为 $x<b$ 时 $J_3=0$。用触发者的速度代替不大于它的 $v_s$。对应指数乘速度在 $[0.6,1)$ 递减，最大值取在 0.6。故每个伙伴的原有负项和额外分配合计至多
$$
  \sum_{k=2}^4\frac{3k}{8}e^{-1.5d_k^2}
      \left(\log k+\mathbf1_{\{k=3\}}\log(4/3)\right)<0.010<0.012 .
$$
此处 $d_2=2.23,\ d_3=2.06,\ d_4=1.95$。见[核验程序](../checks/check_four_slab.py)。

用 $D_i=1-\mathbb E S_i/t$，$L$ 见 [1051 式 (1)](1051-maximum-edge.md)。得到
$$
 \frac{D_i}t-L(w)\ \ge\
 \frac{v_s}{t}\int_b^\infty J_3(x)\phi(D_s(x))
       \left[1-\frac{B_w(x)}{\bar\Phi(D_s(x))}\right]_+dx
                 -0.024-2L(w). \tag{4}
$$
两次 $L(w)$ 包括本行外项的负面和为外项那一行预留的反方向负面。后者放在左边，便于把三行相加。
