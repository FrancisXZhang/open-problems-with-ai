# 966　独立三元组覆盖整个相关立方体，组间扰动只需组内平均强度

2026-12-15。计算机辅助证明草稿，待独立复核。在 [959](../955-960/959-absolute-triples.md) 中，组内每一对的相关绝对值都要求至少 0.2。这里去掉这一逐对下限，相关可以为零。水平仍限于 $0<\alpha\le1/20$，使用等权检验。

## 1　组间独立

令 $Z$ 是任意有限维的中心高斯向量，边际方差均为 1，$p_i=2\Phi(-|Z_i|)$，$F_0=\Pr(\exists k:\ p_{(k)}\le k\alpha/m)$。假设坐标可分成相互独立的组，每组可以是

* 三元组，三条相关可分别在 $[-1/2,1/2]$ 内任取；
* 单项或任意二元组。

令 $t=\alpha/m$。对每个三元组 $B$，记 $h_B=\max_{i\ne j\in B}|R_{ij}|$。有三元组时记 $z_*=G^{-1}(3t)$，$G=2\bar\Phi$。则
$$
 \boxed{\qquad
 F_0\le\alpha-\tfrac12 t^2 z_*^2
               \sum_{B}h_B^2 L(h_B,z_*).
 \qquad} \tag{1}
$$
和只取三元组，空和的整个扣除项按零处理。$L$ 见 [962](962-paired-density.md)，定义 $L(0,z_*)=1$。特别地，有一个三元组含非零相关时严格。

证明如下。最大成功集非空等价于拒绝事件，按成员质量比例分给它的所有成员，故 $\sum_i \mathbb E S_i=F_0$。由 [965 式 (1)](965-sorted-cube.md)，每个正定且 $h_B>0$ 的三元组给出对应的扣除项。该证明对外部只用了 [961](961-forced-moments.md) 的假设。完全独立的组可拆成单项，每项期望份额恰为 $t$。二元组可将相关调到非负，按 [933 第 3 节](../930-935/933-mixed-negative.md) 的两端点比较，期望份额之和至多为 $2t$。

立方体内每个相关阵均半正定，因为所有二阶主子式为正且行列式至少为 $1-3/4-2/8=0$。对全部相关阵用 $(1-\delta)R+\delta I$ 作正定逼近，仍在给定条件内。拒绝事件的边界包含在有限个 $p_i=k\alpha/m$ 的并中，极限分布在其上概率为零。令 $\delta\downarrow0$，右侧由连续性取极限，得到 (1)，也包括完全相关的二元组。

## 2　只用一个均方根

下文设 $m=3N$，$N\ge1$，全由三元组构成，每组内部满足第 1 节的条件。记
$$
 H=\left(\frac1N\sum_B h_B^2\right)^{1/2},\qquad
 \eta(s)=\frac{5s}{3(1+s)},\qquad a=1.95.
$$
定义
$$
  J=\frac{a^2}{18}\frac{\alpha^2}{N}\,H^2
                         \left(\frac{N}{20\alpha}\right)^{\eta(H)},
 \qquad D=\frac{\alpha^{91/50}N^{-41/50}}{250}.
$$
在这些组相互独立的参考分布中，
$$
                            \alpha-F_0\ge J . \tag{2}
$$
事实上 $G(z_*)=\alpha/N,\ G(a)>1/20$，故 [962 式 (3)](962-paired-density.md) 给出
$z_*^2 L(h_B,z_*)\ge a^2 (N/(20\alpha))^{\eta(h_B)}$。令 $b=\log(N/(20\alpha))\ge0$，$\theta(x)=\eta(\sqrt{x})$。函数 $x e^{b\theta(x)}$ 在 $x\ge0$ 凸，因为 $x>0$ 时其二阶导数为
$$
 e^{b\theta(x)}\left[b(2\theta'(x)+x\theta''(x))+xb^2\theta'(x)^2\right],
 \qquad
 2\theta'(x)+x\theta''(x)
       =\frac{5(3+\sqrt{x})}{12\sqrt{x}(1+\sqrt{x})^3}>0 .
$$
零处连续。对 $h_B^2$ 用 Jensen 不等式，再代入 (1) 和 $t=\alpha/(3N)$，即得 (2)。

## 3　允许组间相关

现在 $R$ 为任意半正定相关阵，组内不变，组间可相关。令 $R_0$ 为只保留各组内对角块的矩阵，$P=R_0^{1/2}$，$P^\dagger$ 为 Moore–Penrose 广义逆。写
$$
    \epsilon=\|P^\dagger(R-R_0)P^\dagger\|_{\rm op},\qquad
    F=\Pr_R(\exists k:\ p_{(k)}\le k\alpha/m).
$$
若
$$
           \epsilon\le10^{-4}\min(1,\sqrt{J/D}),
$$
则
$$
                         \boxed{\quad F\le\alpha-0.32J.\quad} \tag{3}
$$
特别地，
$$
 \boxed{\quad
   H\ge 1/5,\quad \epsilon\le10^{-4}
   \quad\Longrightarrow\quad
   F\le\alpha-\frac4{3125}\alpha^{91/50} N^{-41/50}.
 \quad} \tag{4}
$$
以上均不限定相关符号。$\epsilon$ 控制的是组间矩阵作为整体的归一化算子范数。

为证 (3)，在参考模型中用 (2)。[959 第 2 节](../955-960/959-absolute-triples.md) 说明 [953](../949-954/953-equal-comparison.md) 的扰动误差只使用等权、每组三项、参考组独立及整体翻号的对称性，组内相关可为零。[946 式 (1)](../942-948/946-correlated-triples.md) 保证在奇异阵上也有潜变量表示。953 表格中四个误差项至少含 $\epsilon$ 的二次方，分母 $1-128\epsilon$ 随 $\epsilon$ 递减。故 $\epsilon\le10^{-4}$ 时
$$
             |F-F_0|\le0.68D\,(\epsilon/10^{-4})^2 .
$$
这与 (2) 给出 (3)。$H=0$ 时该条件要求 $\epsilon=0$。

若 $H\ge1/5$，则 $\eta(H)\ge5/18>9/50$，且 $N/(20\alpha)\ge1$。以 $9/50$ 代替指数取下界，用 $a^2\,20^{-9/50}/(18\cdot25)>1/250$，得到 $J\ge D$。这证明了 (4)。本篇的常数与分盒核验见[程序](../checks/check_full_cube.py)和[记录](../results/full-cube-checks.txt)。

## 4　例子

设 $N$ 是 6 的倍数，让六分之一的组三条相关为 $(1/2,0,0)$，其余组取单位阵。每组都有零边，但 $H=1/(2\sqrt6)>1/5$。可以如 [959 第 3 节](../955-960/959-absolute-triples.md) 取 $R=P(I+A)P$，其中 $A$ 为任意组内块为零、算子范数不超过 $10^{-4}$ 的实对称阵。例如令所有组间块都为 $10^{-4}I_3/(N-1)$，则 $\|A\|_{\rm op}=10^{-4}$ 且任意两组之间都有非零相关块。还可以把六分之一的组改成三条相关都为 $-1/2$ 的奇异组，$H$ 和结论不变。

这里没有覆盖组间相关较强的一般矩阵，也没有给出所有水平的结论。一般双侧高斯 Simes 猜想未解决。
