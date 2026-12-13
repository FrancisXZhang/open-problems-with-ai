# 354　把平均平方条件的固定幂次改成任意正幂次

2026-12-13。局部证明草稿，待独立复核。补充 [349](349-average-criterion.md) 的条件 (ii)。这里处理平均平方逐渐变小时，少数较强相关与大批较弱相关同时出现的情形。一般猜想仍未解决。

## 1　结论

设 $Z\sim N_m(0,R)$，$R$ 为任意半正定相关阵，允许奇异和任意相关符号。取 $p_i=2\Phi(-|Z_i|)$，记
$$
 F_R(\alpha)=\Pr(\exists\,1\le k\le m:p_{(k)}\le k\alpha/m).
$$
写 $T=\log m$，$r_{ij}=|\rho_{ij}|$ 对 $i\ne j$，**$r_{ii}=0$**，令
$$
 A_m(u)=m^{-2}\sum_{i,j} e^{u T r_{ij}},\qquad
 V_m=m^{-2}\sum_{i,j}T^2 r_{ij}^2,\qquad S_2=\sum_{i<j}\rho_{ij}^2 .
$$
固定 $0<a<1$ 及任意 $q>0$。存在 $C_{a,q},d_a>0$ 及 $m_{a,q}<\infty$，使当 $m\ge m_{a,q}$ 时，
$$
 \boxed{\quad V_m\le T^{-q},\quad A_m(C_{a,q})\le2
 \quad\Longrightarrow\quad
 \alpha-F_R(\alpha)\ge d_a(\alpha/m)^2\log(m/\alpha) S_2
 \quad(0<\alpha\le a).\quad}\tag{1}
$$
可取 $C_{a,q}=C_a(1+1/q)$。指数 25 在 349 条件 (ii) 中固定，此处允许取很小的正常数 $q$。随 $q$ 减小，指数平均对大相关的限制变严，维数起点也可以改变。结论只在 $S_2>0$ 时给出严格余量。

## 2　带可变指数的证明

先证一个覆盖更多情形的充分条件。对充分大的 $m$，令
$$
 0<V_m\le(\log T)^{-65},\qquad
 A_m\!\left(C_a\left(1+\frac{\log T}{\log(1/V_m)}\right)\right)\le2 .\tag{2}
$$
取 $C_a$ 充分大，仅依赖 $a$。则 (1) 的右侧仍成立。若 $V_m\le T^{-q}$，充分大时有 $T^{-q}\le(\log T)^{-65}$ 且 $\log T/\log(1/V_m)\le1/q$。因此 (2) 即推出所述充分性，$V_m=0$ 时用独立等式。

为证 (2) 的效果，先令 $C_a$ 至少等于 349 中的常数。若 $V_m\le T^{-25}$，用该篇的条件 (ii)。若 $\alpha<m^{-10}$，用该篇第 3 节及其极近独立估计，因 $A_m(C_a)\le2$ 已给出 $\max r_{ij}\le1/6000$。余下令 $m^{-10}\le\alpha\le a$，则 $t=\alpha/m,\ L=\log(1/t)$ 满足 $T\le L\le11T$。置
$$
 v=(L/T)^2 V_m,\qquad Q(u)=A_m(u L/T).
$$
对充分大 $m$ 有 $v\le121(\log T)^{-65}\le(\log L)^{-64}$。若 $v<L^{-24}$，用 349 第 2 节中 [139](../101-141/139-weak-pair-expansion.md) 和 [347](347-pair-tail.md) 所处理的两段。这里只需 $Q(B)\le2$，取 $C_a\ge11B$。

若 $L^{-24}\le v\le(\log L)^{-64}$，则 $\log(1/v)\ge\frac12\log(1/V_m)$，且 $\log L\le2\log T$。故 [353](353-many-edges.md) 中的边数满足
$$
 d=\left\lceil 8+\frac{16\log L}{\log(1/v)}\right\rceil
 \le9+64\frac{\log T}{\log(1/V_m)} .
$$
将 $C_a$ 取到至少 $11\cdot64B$，其中 $B$ 同时满足 347 和 353 的要求。于是 $Q(Bd)\le2$，由 353 式 (2) 得
$$
 \alpha-F_R(\alpha)\ge c'_a \alpha^2 v/L=2c'_a t^2 L S_2 .
$$
合并各段即得所需常数，$d_a$ 可取这些下界常数的最小值。

推导中，早排名靠 [351](351-capped-boundary.md) 对份额作一次分部积分，另用 [352](352-boundary-error.md) 的分离路径取出三条相关边。[350](350-averaged-rows.md) 将这些边的平均乘积估计成比 $v$ 高的幂次。晚排名靠 353 中先删去少量位置，再数互不相交的边。所有这些估计都保持原先的 $\alpha$，没有把检验门槛调高。

## 3　一个混合例子

令 $m=n^2$，$n$ 为 3 的倍数。把 $n$ 个位置作为一块，其余 $m-n$ 个位置作为另一块，两块独立。对每块 $s$ 个位置分别取三种夹角为 $120^\circ$ 的平面单位方向 $a_i$，各占 $s/3$ 个。取二维标准高斯 $Y$ 和独立于它、两两相关为 $-1/(s-1)$ 的标准高斯边际 $E_i$。在该块内取
$$
 Z_i=\sqrt u\,a_i^\top Y+\sqrt{1-u}\,E_i .
$$
每块各项之和恒为零。不同位置间的相关为 $u\,a_i^\top a_j-(1-u)/(s-1)$。对大小为 $n$ 的块取固定 $0<u_0<\min(1/4,1/(4C_{a,1}))$。对大小为 $m-n$ 的块取 $u=T^{-3/2}$。

小块贡献 $O(T^2/m)$ 到 $V_m$，因为小块内所有位置对只占 $1/m$。大块中同方向对的比例趋于 $1/3$，其余内积为 $-1/2$，故
$$
 V_m\sim T^2 T^{-3}\left(\frac13+\frac23\cdot\frac14\right)=\frac1{2T}.
$$
在 $A_m(C_{a,1})$ 中，小块内位置合计至多 $m^{-1+C_{a,1}u_0+o(1)}$，大块内的指数均趋零，全部平均趋于 1。因此 (1) 中 $q=1$ 可用。小块同方向相关趋于 $u_0>0$，令 [349](349-average-criterion.md) 条件 (i) 中 $C_a$ 为任何固定正数，单个这种位置对的指数项除以 $m^2$ 都会发散。又 $V_m>T^{-25}$，故该篇条件 (ii) 也不满足。

该例比较两组充分条件。$u_0$ 允许多大及需要多少个检验均未数值化，不能从本例断言某个给定数据集已经符合条件。

## 4　核验

[有限检查](../checks/check_capped_boundary.py) 枚举截断份额、单项的两种门槛和若干 Gram 阵，见[记录](../results/capped-boundary-checks.txt)。[代数脚本](../capped-boundary.smt2) 的[结果](../results/capped-boundary-algebra.txt)只覆盖若干局部蕴含。上述概率积分、插值估计和全部量词仍需独立复核。
