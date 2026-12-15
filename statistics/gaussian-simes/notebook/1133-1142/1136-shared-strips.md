# 1136　两组都可有内部差异时，共用一段中心区间

2026-12-15。解析证明草稿，待独立复核。目标是补上 [1131](../1123-1132/1131-two-to-zero.md) 最后一节的同时极限。本组笔记中大组不再要求 p 值完全重合。[1133](1133-first-failure.md) 至 [1135](1135-central-window.md) 是出发点。这里的时间参数改为全体标签的权重尺度。

## 1　设定

令 $a\to0,\ \alpha=G(a),\ D=1-\alpha,\ w\to0,\ \beta=\alpha w=G(b)$，其中 $G=2\bar\Phi,\ g=2\phi$。大组 $A$ 的权重为 $1-w$，小组 $B$ 的权重为 $w$，组内归一化正权重为 $\pi_i,\omega_j$。各成员的原权重记为 $p_i$。所有变量联合高斯、标准正态边际。两组内部调号后最小相关各自趋于 1，两组之间相关绝对值至多为某个固定 $h_0<1$。组内个数可变。

本篇先假定大组有一个核心 $C$，其组内权重至少为 $3/4$，且核心内两两均方距离至多为 $\epsilon a$，$\epsilon>0$ 充分小而固定。取 $X$ 为核心加权均值再除以标准差。大组各项记作 $Z_i$，小组记作 $Y_j$，通用记作 $U_i$。写
$$
     U_i=r_i X+R_i,\qquad s_i=\sqrt{1-r_i^2}=\operatorname{sd}R_i .
$$
残差向量与 $X$ 独立。按 [1108 第 1 节](../1108-1115/1108-upper-strips.md)，$A$ 组中 $r_i\to1,\ s_i\to0$ 一致成立，$i\in C$ 时 $s_i\le2\epsilon a$，且 $\sum_{i\in C}p_i R_i=0$。在 $B$ 组，最终有 $|r_j|\le h<1$，其中 $h$ 可以固定为 $(1+h_0)/2$。以下按 $X$ 的符号一起翻转，仍写 $R_i$ 表示翻转后的残差，$x=|X|$，观测为 $r_i x+R_i$。允许整个矩阵奇异。

记 $L=\sum_{i\in A}\pi_i\min(a,s_i)$。定义
$$
       E=10\sum_{i\in C}p_i (|R_i|-a/2)_+,\qquad
       z(t)=G^{-1}(\alpha(1-t)).
$$
从现在起，$C_h,c_h$ 表示可变正常数，只依赖 $h$，不依赖 $\epsilon$（在一个充分小的范围内）。有
$$
      \mathbb E E\le C_h e^{-c_h/\epsilon^2}L,\qquad
      \sum_{i\in C}p_i s_i\le L .                                 \tag{1}
$$
因为核心内 $s_i\le2\epsilon a\le a$，用正态一次尾矩即得。以下 $o(L)$ 等包括 $L=0$ 时相应项为零的约定。在固定区间 $0\le t\le0.1$ 上，最终 $1\le z'(t)=\alpha/g(z(t))\le2$，且二阶导数一致有界。

## 2　较低门槛成功的必要条件

令 $F$ 表示存在成功集，门槛为 $G^{-1}(\alpha p(S))$。对门槛 $z<0.1$ 的成功集，设在两组分别舍去原权重 $m_A,m_B$，于是 $z=z(m_A+m_B)$。有 $m_A+m_B\le g(0)z/\alpha<0.1$，核心入选的原权重 $p$ 大于 $1/2$。

对正向入选的核心成员，$R_i\ge z-x$。对反向入选的核心成员，$|R_i|\ge z\ge a$，故 $z-x-R_i\le2|R_i|\le4(|R_i|-a/2)_+$。未入选的核心成员有 $R_i\ge-a/2-(|R_i|-a/2)_+$。用核心加权残差和为零得
$$
        p(z-x)\le a m_A/2+4E/10,\qquad x+E\ge z-a m_A .
$$
所以当 $x+E=z(t)$ 且 $t\in[0,0.1]$ 时，
$$
                   t\ge m_B+\tfrac12 m_A .                         \tag{2}
$$
因为 $G(x+E)\le G(z)+g(0)a m_A$，且 $g(0)a\le\alpha/2$。若 $x+E<a$，则这种成功不可能，由 $z\ge a+m_A+m_B$ 得出。

## 3　按偏移后的坐标积分

在 $0\le t\le0.1$ 写 $y=z(t)$ 并取
$$
   \bar U_i(t)=r_i y+R_i,\qquad U_i^*(t)=\bar U_i(t)-r_i E .
$$
$U_i^*(t)$ 是 $x=y-E$ 时的实际公式，也在 $y-E<0$ 时以同一公式作辅助定义。给两组分配权重
$$
      v_i=p_i/2\quad(i\in A),\qquad v_i=p_i\quad(i\in B).
$$
定义
$$
 \begin{aligned}
   N_m(t)&=\sum_i v_i\mathbf1_{\{|U_i^*(t)|<z(m)\}},\\
   \mathcal G&=\{t:\ N_m(t)>m\text{ 对所有 }0\le m\le t\},\\
   \mathcal H&=\{t:\ U^*(t)\text{ 存在门槛至少为 }0.1\text{ 的成功集}\}.
 \end{aligned}
$$
$\mathcal H$ 用原权重。若 $y-E\ge0$，$t\in\mathcal G$ 排除了第 2 节的成功集。否则取 $m=m_B+m_A/2\le t$，则 $z(m)\le z$，故 $N_m(t)\le m$，矛盾。

激活条件取 $|\bar U_i(t)|<a-2E$。令 $P_A(t),P_B(t)$ 为各组激活成员的 $v_i$ 之和。对激活的成员分别给出下列份额，未激活的成员份额为零。
$$
     i\in A:\quad\frac{v_i}{2(P_A+P_B)},\qquad
     i\in B:\quad\frac{v_i}{P_B+\min(P_A,P_B)} .                    \tag{3}
$$
总和至多为 1。若 $P_A\le P_B$，两个分母至少为 $P_A+P_B$。否则两组各自的总份额至多为一半。没有激活项时总和为零。令 $Q_i(t)$ 表示相应份额除以 $v_i$，未激活时记零。定义
$$
    I_J=\alpha\sum_{i\in J} v_i\,\mathbb E
            \int_0^{0.1}\mathbf1_{\mathcal G\setminus\mathcal H}(t)
                    Q_i(t)\,dt\quad(J=A,B).                         \tag{4}
$$
这里首先按固定的完整残差向量积分，$E$ 也固定。则
$$
       \boxed{\Pr(F^c,x\ge a)\ge I_A+I_B-C_h e^{-c_h/\epsilon^2}L .} \tag{5}
$$
事实上只保留 $y-E\ge a$ 时，由 (2)、(3)，这些份额全部来自未拒绝样本且没有重复计数。又
$$
       g(y-E)\,dy\ge g(y)\,dy=\alpha\,dt
$$
在这个范围成立。去掉的部分 $a\le y<a+E$ 在测度 $\alpha\,dt$ 下质量至多为 $g(0)E$，用 (1) 即可。

## 4　按激活成员固定一行

计算 (4) 的某行 $i$ 时，如 $s_i>0$，先在每个 $t$ 固定 $\bar U_i(t)=s$，其密度为
$$
       f_{i,z(t)}(s)=\phi((s-r_i z(t))/s_i)/s_i .
$$
可取同一组高斯残差 $K_j$ 生成全部 $t$ 的条件路径
$$
       R_j(t)=l_j\,\frac{s-r_i z(t)}{s_i}+K_j,\qquad
       l_j=\operatorname{Cov}(R_j,R_i/s_i),\quad |l_j|\le s_j .
$$
$K$ 的分布与 $s,t$ 无关，$\operatorname{sd}K_j\le s_j$。从现在起 (4) 的该行可按 $ds$、$K$ 的分布与 $f_{i,z(t)}(s)\,dt$ 积分。路径中的 $E$ 也随 $t$ 改变，须重新用第 1 节定义求值。对同一路径，有
$$
 \begin{aligned}
 |\bar U_j(t)-\bar U_j(t')|
      &\le |r_j-l_j r_i/s_i|\,|z(t)-z(t')|,\\
 |E(t)-E(t')|&\le (10L/s_i)|z(t)-z(t')| .                           \tag{6}
 \end{aligned}
$$
后式用正部函数的 Lipschitz 性质与 (1)。若 $t'\le t$ 且成员 $j$ 在 $t'$ 激活，就有
$$
     |U_j^*(t)|<a+(|r_j-l_j r_i/s_i|+10L/s_i)(z(t)-z(t')).           \tag{7}
$$
这里用 $E(t)\le E(t')+|E(t)-E(t')|$。这些路径连续，所以在闭时间段内若 $\mathcal G$ 失效，首次时刻存在，同 [1133](1133-first-failure.md) 第 1 节。后面将分别下界 (4) 的两组贡献。
