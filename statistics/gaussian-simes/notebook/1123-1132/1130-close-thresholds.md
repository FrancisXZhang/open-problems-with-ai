# 1130　低水平下各单组门槛渐近相同时

2026-12-15。解析证明草稿，待独立复核。补充 [1098](../1098-1107/1098-group-radius.md) 至 [1101](../1098-1107/1101-missing-crossings.md) 的权重依赖。这里处理组数固定、各组权重可以趋零但对数为低阶量的情形。

## 1　结论

用 [1099](../1098-1107/1099-isolated-crossings.md) 的记号。令 $a=G^{-1}(\alpha)\to\infty$，组数 $k$ 固定，各组权重 $g_D>0$ 合计为 1，
$$
       m=\min_D g_D,\qquad \log(1/m)=o(a^2).                       \tag{1}
$$
各组内经调号后最小相关趋于 1。按 1098 选代表 $X_D$ 和半径 $u_D$，要求组间代表的相关绝对值至多为固定 $h<1$。写 $U=\sum_Du_D$，$F$ 是原检验拒绝事件，$F^*$ 是代表按各组权重拒绝的事件。若 $A_D$ 为第 $D$ 组单独使用时沿代表符号的成功事件，$S_D=\alpha g_D-\Pr(A_D)$，则对充分靠后的项
$$
     \boxed{\quad \Pr(F)\le\Pr(F^*)-\tfrac12\sum_D S_D,\qquad
             \sum_D S_D>0\ \text{若 } U>0 .\quad}                  \tag{2}
$$
无需对各组内的权重分配加条件。这里没有直接声称任意固定组数的代表检验满足猜想。

取 $b_D=G^{-1}(\alpha g_D)$。因
$$
   (b_D^2-a^2)/2\le\log(1/g_D)\le
                        (b_D^2-a^2)/2+\log(b_D/a)
$$
由 $y\le\lambda(y)\le y+1/y$ 积分得到，(1) 等价于 $\max_D b_D/a\to1$。

## 2　各估计对权重的依赖

设 $\eta=(1-h)^2/1000,\ \tau=1-\eta,\ B=(1+\eta)a,\ T=(1+2\eta)a,\ q_0=G(T)/\alpha$。取固定的组内距离上界 $\sigma=\eta/100$，最终所有 $s_{ij}\le\sigma$。令 $N$ 为 $|X_D|\ge\tau a$ 的组数。以下出现的常数可依赖 $k,h$。所有固定次幂的 $1/m$ 和 $a$ 的乘积都是 $e^{o(a^2)}$。

**单组。** 对所有组，$z(g_D/2)=G^{-1}(\alpha g_D/2)\le(1+\eta/4)a$ 最终成立。于是 1098 第 2 节中 $T$ 首次位置的估计（该篇记为 $X$），以及第 3 节在首次位置后再加入一批成员的下界都不变。组权重只出现在半组门槛和最终乘子，故
$$
       \sum_D S_D\ge\alpha m U e^{-20\sigma^2 a^2}/25 .              \tag{3}
$$

**至多一个代表偏大。** [1099](../1098-1107/1099-isolated-crossings.md) 式 (3) 的两个门槛界由上述半组门槛成立，$q_0^{-1}\le C e^{3\eta a^2}$ 与 $m$ 无关。该篇式 (4) 的高斯积分只用到 $\sum_jw_j\operatorname{sd}(Z_j-X_{D(j)})\le3U$，式 (5) 用到半组门槛。移动时的占比是删去质量除以成功集质量，未用集合权重下界。对至多 $k$ 个代表相加，仍得
$$
 \mathbb E[\Omega\mathbf1_{\{N\le1\}}]\le C\alpha U e^{-10a^2},\quad
 \Omega=\mathbf1_F-\mathbf1_{F^*}
     -\sum_D(\mathbf1_{A_D}-\mathbf1_{\{|X_D|\ge b_D\}}).
$$

**有多个代表偏大时，原检验额外拒绝。** [1100](../1098-1107/1100-joint-crossings.md) 第 1 节取 $\xi=m/(2\lambda(a)),\ C_0=2/m+2/m^2$。有 $\xi^{-1},C_0=e^{o(a^2)}$。该篇式 (5) 的联合密度上界 $Ca\alpha e^{-200\eta a^2}$ 和式 (6) 的残差期望 $CaU$ 不变。第 2 节在无组选出或 $C_0 L\ge\eta a$ 时还需乘
$$
    4 B^2\big((\xi q_0)^{-1}+C_0/(\eta a)\big)
             \le e^{(3\eta+o(1))a^2}.
$$
选出组后的边界区间则只需因子 $4C_0 B$，另有依赖 $k$ 的有限计数。高于 $T$ 时直接用 1099 式 (4)。故
$$
      \Pr(F\setminus F^*,N\ge2)\le C\alpha U e^{-100\eta a^2}.
$$
同一计算对单组使用 $Ca\alpha e^{\eta a^2}$ 的密度上界、$2B/(\xi q_0)$ 或 $2C_0$ 的长度因子，保留该篇式 (2) 的
$\Pr(A_D,|X_D|< b_D)\le C\alpha u_D e^{6\eta a^2}$。

**有多个代表偏大时，原单组失效。** 在 [1101](../1098-1107/1101-missing-crossings.md) 第 2 节，正交坐标尾矩仍为 $O(e^{-125\eta a^2})$。若 $u_D\ge q_0/2$，补回 $u_D$ 只用 $2/q_0$。否则删去的例外成员总权重至多为 $g_Du_D\le u_D$。故式 (5) 中平移量仍为
$$
       \frac{u_D}{\sqrt{1-\sigma^2}}
           \left(|y-y'|+\frac{2}{a q_0}\right),
$$
其中 $y,y'$ 是两个正交坐标取值。该篇第 3 节的比较用到上段的单组估计，增长因子 $e^{6\eta a^2}$ 与 $q_0^{-1}$ 均可由尾矩吸收。对不同的 $D,E$，保持
$$
   \Pr(|X_D|\ge b_D,A_D^c,|X_E|\ge\tau a)
            \le C e^{-90\eta a^2}(S_D+\alpha u_D).
$$

## 3　合并

当 $N\ge2$ 时，$\Omega\le\mathbf1_{F\setminus F^*}
 +\sum_D\mathbf1_{\{|X_D|\ge b_D\}\cap A_D^c}$。所以
$$
     \mathbb E\Omega\le C e^{-90\eta a^2}
                            \left(\sum_D S_D+\alpha U\right).
$$
因 $20\sigma^2<\eta$，由 (1)、(3)，右边至多为 $\tfrac12\sum_D S_D$，在 $U=0$ 时也成立。用 $\Pr(F)=\Pr(F^*)-\sum_D S_D+\mathbb E\Omega$ 得 (2)。
