# 989　任意固定组大小的小水平定理与最优渐近常数

2026-12-15。解析证明草稿，待独立复核。证明不依赖数值计算。尚未取得可代入的显著性水平起点。一般双侧高斯 Simes 猜想仍未解决。

## 1　结论

固定整数 $d\ge2$、$0<\eta\le1/2$ 和 $0<\kappa<4\log 2$。存在 $\alpha_0(d,\eta,\kappa)>0$，使下述命题成立。

设 $Z\sim N_m(0,R)$，$R$ 为半正定相关阵，$p_i=2\Phi(-|Z_i|)$。坐标分为相互独立的组，每组至多 $d$ 项。组内相关可有任意符号，允许奇异与重复。取任意正权重 $w_i$，和为 1，写 $w(S)=\sum_{i\in S}w_i$，要求每个组 $B$ 内 $w_i\ge\eta w(B)$。不同组的总权重之比不限。令
$$
 \begin{aligned}
 F&=\Pr(\exists S\ne\varnothing:\ \max_{i\in S}p_i\le\alpha w(S)),\\
 z_s&=\Phi^{-1}(1-s/2),\quad t_B=\alpha w(B),\quad u_i=w_i/w(B)\quad(i\in B),\\
 V_B&=\sum_{i<j\in B}u_i u_j\rho_{ij}^2\sqrt{1-\rho_{ij}^2},\qquad
 L=\sum_B t_B^2 z_{t_B}^2 V_B .
 \end{aligned}
$$
则当 $0<\alpha\le\alpha_0$ 时，
$$
                 \boxed{\quad F\le\alpha-\kappa L .\quad} \tag{1}
$$
$F=\alpha$ 当且仅当各对不同坐标的相关都在 $\{-1,0,1\}$ 中。常数 $4\log 2$ 是本归一化下的最佳统一渐近常数，即
$$
          \lim_{\alpha\downarrow0}
          \inf_{\substack{\text{满足上述分组、权重条件}\\ L>0}}
                    \frac{\alpha-F}{L}=4\log 2. \tag{2}
$$
下确界允许总项数、组数、权重和相关阵全部随 $\alpha$ 改变。这里没有断言有限 $\alpha$ 时 (1) 可取 $\kappa=4\log2$。

**普通等权 Simes 推论。** 对任意固定的 $d$，存在只依赖 $d$ 的 $\alpha_d>0$。对于任意有限 $m$、任意分块对角相关阵且块大小至多 $d$、任意 $0<\alpha\le\alpha_d$，
$$
 \Pr(\exists k:\ p_{(k)}\le k\alpha/m)
 \le \alpha-\left(\frac\alpha m\right)^2
       \sum_B z_{\alpha|B|/m}^2
                      \sum_{i<j\in B}\rho_{ij}^2\sqrt{1-\rho_{ij}^2}.
$$
取 $\eta=1/d,\ \kappa=1$ 即得。特别地，$m$ 可远大于 $\alpha^{-1}$。这里不能把 $d$ 也任意增大而仍使用同一个 $\alpha_d$。

## 2　逐组证明

对 [983](983-exterior-window.md) 的份额证明更强的逐组式
$$
             t_B-\mathbb E H_B\ \ge\ \kappa t_B^2 z_{t_B}^2 V_B . \tag{3}
$$
若 $V_B=0$，同组内完全相同的双侧 p 值可合并。剩余代表间相关为零，联合高斯性给出独立，因此固定任何外部时取等号。对其余情形反设不存在统一的起点。于是有 $\alpha\to0$ 的系统序列，每个系统有一个 $V_B>0$ 的组违反 (3)。固定其项数并取子列使 $u_i$ 收敛。以下简记 $t=t_B,\ a=z_t$，故 $ta^2\to0$。

按 [987](987-extreme-directions.md) 为每对取 $a\arccos|\rho_{ij}|$ 的扩展实极限。若有一个极限严格介于 0 和无穷，987 式 (4) 给出 $t-\mathbb E H_B$ 至少为某个正数乘 $t$，因为 $V_B\le1/2$，这与违反 (3) 矛盾。

剩下的极限全是零或无穷。按 [988](988-merging-directions.md) 将趋于零的类内各项换成代表的副本，再合并副本、相加质量。设新组的份额为 $H^*(B)$，相关量为 $V_B^*$。本组总质量不变，各代表的归一化权重仍至少为 $\eta$，外部数据的分布不变。两模型满足
$$
 \mathbb E H^*(B)-\mathbb E H_B\ge c t\Delta,\qquad
               t^2a^2|V_B-V_B^*|\le C t^2a\Delta .
$$
当 $\Delta=0$，两式左边均为零。因 $ta\to0$，只需对合并后的组证明 (3)，此处无须对原命题使用归纳假设。

若只剩一个代表，其期望份额恰为 $t$，$V_B^*=0$。否则令 $r$ 为不同代表间的最大相关绝对值。每对的缩放角趋于无穷，故 $a\sqrt{1-r^2}\to\infty$。取子列使 $r$ 收敛。

* 若极限为正，[985 式 (6)](985-separated-tails.md) 给出 $(t-\mathbb E H^*(B))/(t^2a^2)\to\infty$。这里使用 [984 式 (5)](984-pair-constant.md) 控制最强的一对。
* 若极限为零，[986 式 (5)](986-weak-separation.md) 与 [984 式 (4)](984-pair-constant.md) 给出 $t-\mathbb E H^*(B)\ge(4\log 2-o(1))t^2a^2 V_B^*$，因为把每个因子 $\sqrt{1-\rho_{ij}^2}$ 换成 1 只会增大 $V_B^*$。当 $r=0$ 时直接用独立等号。

两者对充分靠后的序列项都给出 (3)，矛盾。此证明中只有一个组需要选取子列，其他组只用 [983 式 (1) 至 (4)](983-exterior-window.md)。因此起点对组数和全部外部配置的**分布**一致。没有断言对任意固定外部数据都有 (3)。

## 3　求和、严格性和常数

最大成功集中各项份额合计为 1，无成功集时合计为零，所以 $F=\sum_B\mathbb E H_B$。逐组相加即得 (1)。若有一对满足 $0<|\rho_{ij}|<1$，则 $L>0$，所以严格。其余情形用 $V_B=0$ 时的逐组等号。任取 $\kappa<4\log 2$ 得到 (2) 的下极限界。[984 式 (6)](984-pair-constant.md) 用等权单组、两项、相关 $\rho=\alpha$ 达到匹配的上极限界，对每个 $d\ge2,\ \eta\le1/2$ 都允许此例。

## 4　和已有草稿的关系

[267](../262-267/267-two-pass.md) 在等权且 $m\le\alpha^{-19/20}$ 时对相关阵没有分组要求。本篇允许任意大的 $m$，需要独立分组。[831](../825-832/831-fixed-blocks.md) 对固定组大小、组内等权和充分弱的相关允许所有水平。本篇对组内相关大小没有要求，水平须充分小。[981](../976-982/981-all-independent-triples.md) 对等权且每组至多三项给出了实际可用的 5% 上限。本篇对四项和更大的组尚不能据此写成 5%。

一个例子是任意多个互相独立的四元组，每组为 $(X,Y,(X+Y)/\sqrt2,(X-Y)/\sqrt2)$，其中 $X,Y$ 独立标准正态。各组可以任意旋转、改变角度或改成满秩，只要仍满足方差为 1 和组间独立。等权时都可用同一个 $\alpha_4$。
