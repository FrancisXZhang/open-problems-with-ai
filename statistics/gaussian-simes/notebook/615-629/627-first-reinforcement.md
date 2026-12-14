# 627　第一次强化之前的全部项与显式步长

2026-12-14。解析证明草稿，待独立复核。续 [626](626-bridge-recursion.md)，仍取 $A,c>0$，$H=A+c$。先允许任意期望测度均匀的随机概率测度 $\nu$。记
$$
 q(c)=\Psi(A,c;\nu),\qquad q^+(t,c)=\Psi(A+t,c;\nu_t^+).
$$

## 1　第一步改变原分块以前的总和

置
$$
 U(c)=\int_0^\infty A e^{-(A+c)t-t^2/2}\,q^+(t,c)\,dt.
$$
则有精确等式
$$
 \boxed{\quad q(c)=U(c)+\int_0^\infty(c+s)e^{-As} U(c+s)\,ds .\quad} \tag{1}
$$
事实上 [626 式 (1)](626-bridge-recursion.md) 给出 $q(c)=U(c)+J(c)$，其中
$$
 J(c)=e^{(A+c)^2/2}\int_c^\infty r e^{-(A+r)^2/2}q(r)\,dr .
$$
因此 $J'(c)=A J(c)-c U(c)$。由 $0\le J(c)\le q(c)\le1+A/c$，乘以 $e^{-Ac}$ 积到无穷即可。公式只需 $q$ 连续。

在 (1) 里第一次强化的步长为 $t$，此前空余参数的增量为 $s$。联合分布在 $s=0$ 的一部分密度为 $A e^{-(A+c)t-t^2/2}\,dt$，在 $s,t>0$ 的部分密度为
$$
 A(c+s)e^{-A(s+t)}e^{-(c+s)t-t^2/2}\,ds\,dt.
$$
它们都是非负的，且 $s+t$ 的密度恰为 $A e^{-A r}$，$r>0$。确实，固定 $r=s+t$ 后需验证
$$
 e^{-cr-r^2/2}+\int_0^r(c+s)e^{-c(r-s)-(r^2-s^2)/2}\,ds=1,
$$
这就是一阶微积分公式。每次改变原分块之前，两个参数的总增量分布与初始 $c$ 无关。

## 2　空余参数很大时的显式下界

令
$$
 L(A,c)=\frac Ac\left(2+\log(1+(A+c)^2)\right).
$$
则
$$
 \boxed{\qquad 1-L(A,c)\le q(c)\le 1+A/c.\qquad} \tag{2}
$$
这里只需要边际均匀。对高斯问题，[622 式 (6)](622-critical-minimum.md) 在固定 $A$ 且 $c$ 很大时阶数更好，那里有未数值化的常数。

先考虑有限表，参数 $a_i$ 合计为 $A$。抽取 [616](616-critical-test.md) 的 $P_{a,c}$ 权重。给定质量 $v$，总质量 $T$，若有成功集，则把 1 按质量比例分给最大成功集的成员。由于成功集的并也成功，分配有定义。第 $i$ 项所得至多
$$
 \frac{v_i\mathbf1_{\{p_i\le T\}}}{\max(v_i,p_i)}.
$$
对 p 值积分得 $F(v)\le\sum_i v_i(1+\log(1/v_i))$，这里放大了 $T\le1$。

按 $v_i/\mathbb E_P v_i$ 给第 $i$ 项的质量分布重新加权，所得密度为
$$
 \frac{g_{a_i}(u)f_{H-a_i}(1-u)}{g_H(1)},\qquad 0<u<1 .
$$
这是 [625 式 (4) 前的条件均值公式](625-endpoint-exclusion.md) 和卷积的直接推论。将 $a_i$ 改为 0 给出另一个概率密度。原密度与后者之比为
$$
 \frac{H-a_i}{H}\exp\left(-\frac{a_i^2}{2u}
             +\frac{H^2-(H-a_i)^2}{2(1-u)}\right),
$$
随 $u$ 递增。因两个密度积分相同，原分布对递减函数 $\log(1/u)$ 的期望较小或相等。在参数 0 的分布下，$u$ 与 $N^2/(H^2+N^2)$ 同分布，其中 $N$ 标准正态，由换元可验。于是
$$
 \mathbb E\log(1+H^2/N^2)
 \le\log(1+H^2)+\mathbb E(-\log N^2)_+
 \le\log(1+H^2)+2\sqrt{2/\pi}.
$$
最后一步将 $|N|$ 在 $(0,1)$ 的密度放大到 $\sqrt{2/\pi}$。由 $\sum_i\mathbb E_P v_i=A/H$、$q(c)=H(1-\mathbb E_P F)/c$ 得 (2)。一般测度用 [626 第 2 节](626-bridge-recursion.md) 的条件抽样逼近即可。

## 3　固定规模与全局下确界的严格间隔

现在 $\nu=\nu_\mu$。设 $b_*<1$，$\Delta=1-b_*$。取任意 $C>0$ 满足 $L(A,C)\le\Delta/2$。这样的 $C$ 总存在，且 $L$ 随 $c$ 递减，因为 $c\,\partial_c\log(1+(A+c)^2)<2$。则
$$
 \boxed{\qquad b(A)\ge b_*+\frac\Delta2\,e^{-AC}\frac{C}{A+C} .\qquad} \tag{3}
$$
证明。对 $c\ge C$ 已有 (2)。对 $0<c<C$，记 $D(c)=q(c)-b_*\ge0$。由 [626](626-bridge-recursion.md) 的高斯构造，强化项也都不低于 $b_*$。只保留空余参数增加的项，得到
$$
 D(c)\ge\int_c^\infty r\,e^{-A(r-c)-(r^2-c^2)/2}D(r)\,dr .
$$
反复代入，将中间值全部限制在 $(c,C)$，最终值 $r\ge C$。若有 $n$ 个中间值，积分乘数为
$(\int_c^C s\,ds)^n/n!$，因为中间变量有顺序，指数中的差相加相消。对所有 $n\ge0$ 求和是下界，直接对上式的 $(c,C)$ 部分迭代即可。于是
$$
 D(c)\ge \frac{\Delta}{2}e^{-A(C-c)}
     \int_0^\infty (C+t)e^{-At-Ct-t^2/2}\,dt .
$$
最后的积分是一个非负变量 $W$ 的 $\mathbb E e^{-AW}$，其生存函数为 $e^{-Ct-t^2/2}\le e^{-Ct}$。用分部积分得该期望至少为 $C/(A+C)$。让 $c\downarrow0$ 用 [622 式 (2)](622-critical-minimum.md)，再取下确界，得到 (3)。所以一旦 $b_*<1$，任何趋于 $b_*$ 的临界模型序列都必须有 $A\to\infty$。本结论没有排除这种序列。

## 4　从已有最小值算出严格下降的步长上界

假设已知 $b(A)=1-d<1$ 及一个最小元 $(c,\nu_\mu)$。由 [625](625-endpoint-exclusion.md) 有 $c>0$。选 $C$ 使 $L(A,C)\le d/2$，所以 $c<C$。令
$$
 D=C-c,\qquad H=A+c,\qquad
 P_D=\frac{C}{A+C}\,e^{-HD-D^2/2},\qquad
 T=\sqrt{H^2+2\log(4/(dP_D))}-H.
$$
那么存在 $0<t\le T$ 和一个可强化方向 $x$，使
$$
 \boxed{\quad
 \Psi(A+t,c;\nu_{\mu_{x,t}})\le b(A)-dP_D/8 .
 \quad} \tag{4}
$$

由 [626 第 4 节](626-bridge-recursion.md)，空余参数增加 $t\ge D$ 的部分，改善量至少 $d/2$，概率至少 $P_D$，用第 3 节最后的积分。故强化项中 $b(A)-q^+(t,c)$ 的带权积分至少为 $dP_D/2$。由于 $b(A)-q^+(t,c)\le1$ 且超过 $T$ 的全部权重是 $e^{-HT-T^2/2}=dP_D/4$，在 $0<t\le T$ 内仍保留至少 $dP_D/4$。总权重至多 1，故存在满足 (4) 的参数和方向。由 $c<C$，这个区间上界也可进一步用 $A,C,d$ 放大。

一般猜想仍要求证明 $b(A)=1$。这一递推只保证在更大的规模找到更小的比值，步长和降幅都依赖当前参数。
