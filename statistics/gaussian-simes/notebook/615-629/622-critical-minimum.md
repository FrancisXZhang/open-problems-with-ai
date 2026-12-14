# 622　临界分块的最小值与一般猜想

2026-12-14。解析证明草稿，待独立复核。沿用 [617](617-bridge-maximum.md) 的桥和 [621](621-bridge-compactness.md) 的随机测度 $\nu_\mu$。参数 $A>0,\ c\ge0$。记
$$
 \begin{aligned}
 \Psi(A,c;\nu)&=\mathbb E\frac{\mathbf1_{\{ M_t^{A+c}>A\nu([0,t])\ \forall\,0<t\le1\}}}
                                     {1-\tau_A^{A+c}},\\
 b(A,c)&=\inf_\mu\Psi(A,c;\nu_\mu),\qquad b(A)=\inf_{c\ge0}b(A,c).
 \end{aligned}
$$
这里 $\mu$ 遍历实 $\ell^2$ 单位球上的确定概率测度，桥与测度独立。允许单个期望为无穷。下面证明两个下确界都能达到，且
$$
 \boxed{\qquad
 0<b(A)\le1,\qquad
 \lim_{A\downarrow0} b(A)=1,\qquad
 b(A)\ \underset{A\to\infty}{\searrow}\ b_* .
 \qquad} \tag{1}
$$
$b_*$ 是 [616](616-critical-test.md) 中全部有限等权高斯表的归一化接受概率下确界。一般猜想等价于每个固定 $A$ 都有 $b(A)=1$。下文未证明这个等式。

## 1　参数连续性

先允许任意与桥独立、期望为均匀测度的随机概率测度 $\nu$。用 $f_L(y)=\min(L,1/y)$ 截断权函数，$f_L(0)=L$。截断后的期望对 $(A,c,\operatorname{Law}(\nu))$ 联合连续，测度与测度的分布都用弱拓扑。

具体地，令一列参数趋于给定三元组。把各桥写成同一中心桥加线性函数，得到路径的一致收敛。对极限桥和任一确定高度 $0\le b\le A$，到达时刻小于 1，随后立刻超过它，见 [617 第 1 节](617-bridge-maximum.md)。故当高度同时趋于 $b$，到达时刻几乎必然收敛。下界由到达以前任一紧时间段上的严格间隔给出，上界用到达后任意近处的严格超过。取 $b=0$ 时只需上界。对任意固定网格，各个 $\nu([0,s_j])$ 联合依分布收敛，因为极限测度在每个固定格点几乎必然没有原子。由独立性，上述到达时刻的连续性可条件于极限测度使用。

现在照 [618 第 3 节](618-growing-core.md) 的上、下网格事件夹逼。在任意 $[h,1]$ 上网格比较均以正时间为门槛，正高度的到达时刻有密度，且极限桥的最小差为零的概率为零。对 $(0,h]$ 用 [617 式 (4)](617-bridge-maximum.md)，误差至多 $C L\sqrt h$，常数对当前收敛序列一致。由此得截断连续性。

令 $L$ 增大，得到 $\Psi$ 的联合下半连续性。若 $c>0$，去掉指示量的权函数期望等于 $(A+c)/c$，沿序列也收敛。与 [618 第 5 节](618-growing-core.md) 一样，这给出联合连续性。若 $c=0$，固定 $A,\nu$，仍有
$$
 \lim_{s\downarrow0}\Psi(A,s;\nu)=\Psi(A,0;\nu) \tag{2}
$$
由 [617 式 (3)](617-bridge-maximum.md) 和单调收敛即得。

## 2　从有限矩阵到最小值

由 [621](621-bridge-compactness.md)，允许的 $\operatorname{Law}(\nu_\mu)$ 组成紧集。故 $b(A,c)$ 能达到，对 $c>0$ 联合连续，对 $c\ge0$ 联合下半连续。固定 $A$，将 (2) 用于零端点的最小元得 $\lim_{s\downarrow0}b(A,s)=b(A,0)$。

若 $V(\mu)=0$，则
$$
 \Psi(A,c;\nu_\mu)=1 . \tag{3}
$$
事实上，用 [621 第 3、4 节](621-bridge-compactness.md) 的独立组构造，合并相同 p 值后每张有限表由 [39](../001-050/39-independent.md) 知归一化接受概率等于 1。[618](618-growing-core.md) 给出 $c>0$ 的等式，(2) 补齐 $c=0$。因此 $b(A,c)\le1$。

固定任意 $k_m/\sqrt m\to A$ 和 $\delta_m\sqrt m\to c$，水平 $\alpha_m=1-\delta_m\in(0,1)$。记 $D_m$ 为相关阵 $R_{k_m}\oplus I_{m-k_m}$ 上 $(1-F_m)/\delta_m$ 的最小值。这里 $R_{k_m}$ 遍历所有半正定相关阵，有限维的紧性和概率连续性保证最小值存在。则
$$
 \liminf_m D_m\ge b(A,c),\qquad
 c>0\ \Longrightarrow\ \lim_m D_m=b(A,c). \tag{4}
$$
下界沿实现下极限的最小表再抽子列，用 [621](621-bridge-compactness.md) 和 [618](618-growing-core.md)。上界用 [621](621-bridge-compactness.md) 实现任意最小元，再用 [618](618-growing-core.md)。若 $c=0$ 且可以自由选择 $\delta_m$，则存在一列达到 $b(A,0)$。取 $c_j\downarrow0$，每个固定 $j$ 用 $\delta_m=c_j/\sqrt m$，从充分大的 $m_j$ 开始误差至多 $1/j$。选 $m_j$ 严格递增，在 $m_j\le m<m_{j+1}$ 使用第 $j$ 个水平即可。这里不对预先指定的零端点序列断言等号。

## 3　固定规模下的统一正下界

这一步仍只要求 $\mathbb E\nu$ 均匀。将 $M^{A+c}$ 降为 $M^A$，并把分母的倒数放低至 1。取
$$
 h=\frac1{256(1+A^2)} .
$$
对 $0<u\le h$，若在 $(u/2,u]$ 有失败，则中心桥直到 $u/2$ 的最大值至多 $A\nu([0,u])$。由 [617 式 (1)](617-bridge-maximum.md) 取终点为 0，密度比至多 $\sqrt2$。用反射式和 $2\Phi(x)-1\le\sqrt{2/\pi}\,x$，失败概率至多 $2A\sqrt u$。对 $u=h,h/2,\ldots$ 求和得失败概率小于 $8A\sqrt h\le1/2$。记通过 $(0,h]$ 上所有比较的事件为 $D$。

对 $0\le t\le h$ 将桥写成 $X_t^A=(t/h)X_h^A+U_t$。由协方差，整条 $U$ 与 $X_h^A$ 独立。给定 $U,\nu$，事件 $D$ 和 $\{X_h^A>A\}$ 都随同一标量 $X_h^A$ 单调增加，故交集的条件概率至少为两条件概率之积。后一事件的条件概率恒定，且它保证之后所有时刻通过。因此
$$
 \boxed{\qquad
 b(A,c)\ge\tfrac12\bar\Phi\!\left(A\sqrt{(1-h)/h}\right)>0 .
 \qquad} \tag{5}
$$
这里的估计随 $A$ 增长会趋于零。它没有给出 $b_*>0$。

## 4　控制两个远端

对 $0<A<1$，由 [610 式 (1)](../607-614/610-sparse-error.md) 和 (4)，再用 (2) 处理零端点，得到
$$
 b(A,c)\ge1-C A^3(1+\log(1/A^2))^4 .
$$
另一方面，对 $c\ge1$ 有
$$
 b(A,c)\ge 1-C A^2 c^{-2}(1+\log c)^2 . \tag{6}
$$
确实，在 [612 第 1、2 节](../607-614/612-random-pair-moments.md) 中，尾概率、路径计数和两次条件期望只要求 $k\le m$，见 [614 第 5 节](../607-614/614-all-level-sparse.md)。无需该篇第 3 节的概率下界。合用 [608 式 (1)](../607-614/608-secondary-mass.md) 得 $D_m\ge1-C\tau w(1+\log(1/w))^2$，其中 $\tau=k_m^2\alpha_m/m\to A^2$，$w\to1/(16c^2)$。应用 (4) 即得 (6)。

若 $b(A)<1$，由 (6) 可将最小化限制在有界闭区间，再用下半连续性。若 $b(A)=1$，则 (3) 直接给出最小元。

## 5　加入独立项，保持同一个比值

任取 $D>0$。把背景中的 $\lfloor D\sqrt m\rfloor$ 个独立项改列为分块成员，整张有限表不变。新的经验极限是
$$
 \nu'=\frac{A\nu_\mu+D\,\mathrm{Unif}[0,1]}{A+D}.
$$
它由 $\mu'=(A\mu+D\delta_0)/(A+D)$ 实现。两次使用 [618](618-growing-core.md)，先对 $c>0$ 再用 (2)，得
$$
 \Psi(A+D,c;\nu')=\Psi(A,c;\nu_\mu).
$$
故 $b(A,c)$、$b(A)$ 均随 $A$ 不增。由 (4)、(2)，$b(A,c)\ge b_*$。而 [616 式 (4)](616-critical-test.md) 的每个有限原表都可以用原单位向量上的有限支撑测度实现，按 [617 式 (2)](617-bridge-maximum.md) 其值正是对应的 $\Psi$。因此 $\inf_{A>0}b(A)=b_*$，证明 (1)。

[下一篇](623-endpoint-derivative.md)研究有限个方向在零端点的右导数。
