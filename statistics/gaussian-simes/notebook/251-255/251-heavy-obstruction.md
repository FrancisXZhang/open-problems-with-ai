# 251　一个重坐标和许多轻坐标使三元组估计提前失效

2026-12-13。方法的限制，待独立复核。这里给出 [248 第 5 节](../248-two-neighbor-classes.md) 的估计在提高维数指数后会失败的一个例子。[250](../250-fourteen-fifteenths.md) 的指数是 $14/15$。本例的指数满足 $14/15<0.937<2\sqrt2/3$，最后一个数来自 [239](../239-triple-obstruction.md)。例中 Simes 不等式对所有水平都成立。[252](252-anchor-integral.md) 还将直接算出趋近等号的首项。

## 1　模型

小数均为精确有理数。令
$$
\gamma=0.937,\quad b=0.65194,\quad r=0.115,\quad t=0.17254,\quad U=1+\gamma.
$$
取 $m=\lfloor\alpha^{-\gamma}\rfloor,\ N=\lfloor\alpha^{-b}\rfloor,\ w=1/m,\ L=1-Nw,\ V=Nw$。以下 $\alpha\downarrow0$，最终 $N\ge2,\ L>w$。以 $C,\epsilon_0,\ldots,\epsilon_N$ 为独立标准正态，令
$$
 Z_0=\frac r{\sqrt t} C+\sqrt{1-r^2/t}\,\epsilon_0,\qquad
 Z_j=\sqrt t\,C+\sqrt{1-t}\,\epsilon_j\quad(1\le j\le N).
$$
所有边际方差为 1，中心与其余项的相关为 $r$，其余项两两相关为 $t$。由于 $0<r^2<t<1$，相关阵正定。中心项的权重为 $L$，其余每项权重为 $w$。将中心复制为 $m-N$ 项，得到原问题的等权奇异例子。任何成功集若用到中心的一份拷贝，就可以加入它的全部拷贝。故精确合并后正是上述加权系统。下面所有三元组和两项余量都在合并后计算。

设 $G=2\bar\Phi,\ p_j=G(|Z_j|)$。成功是某个非空集的全部 p 值至多为 $\alpha$ 乘该集合的总权重，概率记作 $F$。沿用 [225 第 1、2 节](../225-triangle-cost.md) 的 $P_{ij},D=\sum_{i<j}P_{ij}$ 和未放宽的 $C_T$，最小权重下界取 $w_0=\alpha^\gamma$。全部边均强。

## 2　两项余量和接近等号

写 $I_0=\{p_0\le\alpha L\}, I_j=\{p_j\le\alpha w\}$，后者限于轻项。定义
$$
 j_0=1+\frac{(\sqrt U-r)^2}{1-r^2},\qquad
 h=j_0-b,\qquad d=\frac{2U}{1+t}-2b .
$$
有
$$
 N\Pr(I_0\cap I_1)=\alpha^{h+o(1)},\qquad
 \binom N2\Pr(I_1\cap I_2)=\alpha^{d+o(1)},\qquad
 2.000027<h<2.000028<2.000058<d<2.000059 . \tag{1}
$$
确实，除以 $a=G^{-1}(\alpha)$ 后，两个门槛分别趋于 $1,\sqrt U$。二元正相关 $s$ 的协方差阵记作 $R_s$。对极限门槛向量 $v=(1,\sqrt U)$ 或 $(\sqrt U,\sqrt U)$，对应的 $R_s^{-1}v$ 各分量为正，第一种用 $r\sqrt U<1$。每种符号用非负向量 $aR_s^{-1}v$ 作指数倾斜，得上界 $\alpha^{v^\top R_s^{-1}v+o(1)}$。正象限取实际两门槛上方各宽 $1/a$ 的矩形，密度积分给相同指数的下界。这里 $a^2\sim 2\log(1/\alpha)$。

两项余量等于两个单项同时成功的概率，减去两个单项均失败但联合成功的概率。由二元单调性有 $0<D\le\sum_{i<j}\Pr(I_i\cap I_j)=o(\alpha^2)$，严格性也可从 252 的首项得到。单项并的二阶 Bonferroni 下界给出 $F\ge\alpha-o(\alpha^2)$。按 [248 式 (1)](../248-two-neighbor-classes.md) 的记号，$\sum_{i<j}\alpha^{J_{ij}-2}=\alpha^{h-2+o(1)}=o(1)$，这里 $x_0=1+o(1)$，轻项指数为 $U+o(1)$。故仅凭接近等号和这条计数限制不能避开本例。

## 3　三元组下界

对任意两个轻项 $i,j$，考虑事件
$$
 \alpha(L+w)< p_0\le\alpha(L+2w),\qquad
 \alpha L/2\le p_i,p_j\le \alpha L . \tag{2}
$$
这三项共同成功，其中的任何单项或两项都失败。225 第 2 节第 3 条取 $\ell=1$，得 $0<u=p_0/\alpha-L-w\le w$，于是 $C_{\{0,i,j\}}\ge w/\max(u,w_0)\ge1$。

设 $R_3$ 为这三项的相关阵。令
$$
 c=\mathbf1^\top R_3^{-1}\mathbf1
 =1+\frac{2(1-r)^2}{1+t-2r^2}.
$$
可先给定中心，再对残差阵 $(1-t)I_2+(t-r^2)\mathbf1\mathbf1^\top$ 求逆得到此式。只取 (2) 在正象限的长方体。所有坐标除以 $a$ 一致趋于 1，所以其中的密度为 $\alpha^{c+o(1)}$。各区间的 p 值均与 $\alpha$ 同阶，由 $x\le -G'(x)/G(x)\le x+1/x$，中心区间长度与 $w/a$ 同阶，轻项区间长度与 $1/a$ 同阶。故
$$
 \sum_{T:\ |T|=3}\mathbb E C_T
 \ \ge\ \alpha^{c+\gamma-2b+o(1)},\qquad
 1.999897<c+\gamma-2b<1.999898 .
$$
这就证明三元组和除以 $\alpha^2$ 也趋于无穷，因而其与 $D$ 的比值发散。这里计算的是期望的和，完全没有用到不同三元组事件的互斥性。不能由此推出任何维数指数上的最优分界。

## 4　原不等式在本例成立

对任一坐标 $i$，给定 $|Z_i|=x$，公共因子 $|C|$ 的条件分布为 $|\lambda_i x+\sqrt{1-\lambda_i^2}E|$，$\lambda_i$ 是模型中 $C$ 的系数，$E$ 为标准正态。对任意固定正门槛，这个折叠正态的超越概率随 $x$ 不减，由两尾求导即得。给定 $|C|$ 后，其余绝对投影相互独立，且各自的分布同样随 $|C|$ 随机不减。因此给定 $p_i\le u$ 后，其余 p 值的任意坐标递减事件的概率随 $u$ 不增。

把 $p_i$ 强制为零，令 $Q_i$ 为此时最大成功集的总权重。所有成功集的并仍成功。原最大成功集含 $i$ 当且仅当 $p_i\le\alpha Q_i$，此时总权重仍为 $Q_i$。设 $q_1<\cdots<q_s$ 列出强制后可能的正质量，$A_k(u)=\Pr(Q_i\ge q_k\mid p_i\le u)$。按实际成功成员分配 $w_i/Q_i$，第 $i$ 项的平均份额除以 $\alpha w_i$ 为
$$
 \sum_{k=1}^s\Pr(Q_i=q_k\mid p_i\le\alpha q_k)
 =1+\sum_{k=2}^s[A_k(\alpha q_k)-A_k(\alpha q_{k-1})]\le1 .
$$
相加得到 $F\le\alpha$。这个论证也适用于任意非负载荷的单因子独立残差模型。

[有理数检查](../checks/audit_anchor_gap.py)用整数平方根夹住 $\sqrt U$ 并检查 (1)、(2) 后的幂次及后两篇用到的数值，见[输出](../results/anchor-gap-checks.txt)。概率论证仍需独立复核。
