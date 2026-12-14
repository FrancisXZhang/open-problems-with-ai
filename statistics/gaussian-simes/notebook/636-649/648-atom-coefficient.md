# 648　单个跳点右边的平方根主项和它消失的条件

2026-12-14。解析证明草稿，待独立复核。续 [644](644-insertion-mass.md) 至 [647](647-density-positive.md)。先给定 $\nu$，假设 $L(\nu)=\int t^{-1/2}d\nu(t)<\infty$。在 $p\in(0,1)$ 有一个原子，参数为 $a=A\nu(\{p\})>0$。固定 $A,c>0$。

**结论。** 对 [645 式 (1)](645-split-density.md) 的密度，有
$$
 \int_p^{p+\delta} K_\nu(t)\,dt
     =C_\nu(p)\sqrt{\delta}+o(\sqrt{\delta})\qquad(\delta\downarrow0).
 \tag{1}
$$
左侧对每个 $0<\delta\le 1-p$ 至多为 $C(A,c,a)\sqrt\delta$，且
$$
 \boxed{\qquad C_\nu(p)>0
 \quad\Longleftrightarrow\quad
 \int_{(p,1]}(t-p)^{-1/2}\,d\nu(t)<\infty .\qquad} \tag{2}
$$
单独的原子不放进该积分。本篇的证明用 [645 第 2、3 节](645-split-density.md) 的非负积分公式，对确定的测度同样成立，不要求给定测度下某个随机 p 值仍均匀。

## 1　把一个原子的到达时间单独积分

用 $W(t)$ 表示按 [644](644-insertion-mass.md) 的零漂移方法对删去原子后的高度 $R(t)-a\mathbf1_{\{t\ge p\}}$ 取得的累计时间。原过程可按分布写成
$$
 V(t)=W(t)+v\mathbf1_{\{t\ge p\}},
$$
其中 $v$ 独立，密度为 $f_a$。置
$$
 b(t)=t-W(t),\quad D_-=\{b(t)>0\ (0<t<p)\},\quad
 z=\min_{p\le t\le1} b(t),\quad
 e_\delta=\min_{p+\delta\le t\le1} b(t)-z .
$$
即使没有通过障碍，仍有 $0\le e_\delta\le\delta$。原表通过的条件为 $D_-$ 与 $v<z$，此时 $m(p)=z-v$，$m(p+\delta)=z-v+e_\delta$。

由 [645 式 (4)](645-split-density.md) 在区间上积分后取期望，给定 $W$ 时若 $D_-$ 不成立或 $z\le0$，贡献为零。否则令 $u=z-v$、$w=1-W(1)-z\ge e_\delta$。用 [644](644-insertion-mass.md) 的 $k_c$，贡献等于
$$
 I(e_\delta)=\frac1{\sqrt{2\pi}}\int_0^z f_a(z-u)
     \int_0^{e_\delta}(u+r)^{-3/2}k_c(w-r)\,dr\,du . \tag{3}
$$
因为积分中新增质量为 $u+r$，余量为 $1-W(1)-v-u-r=w-r$。由
$$
 \int_0^\infty\int_0^e (u+r)^{-3/2}\,dr\,du=4\sqrt e ,
$$
得 $I(e)\le 4\|f_a\|_\infty\|k_c\|_\infty\sqrt e/\sqrt{2\pi}$。若 $e\downarrow0$，同时把 $u,r$ 除以 $e$ 并用相同的可积函数支配，则
$$
 I(e)/\sqrt e\ \longrightarrow\ \frac4{\sqrt{2\pi}}f_a(z)k_c(w).
$$
若 $e_\delta=0$，对应贡献直接为零。

## 2　紧接跳点之后的增量

记 $\lambda$ 为删去该原子后在 $(p,1]$ 上的参数测度平移到 $(0,1-p]$ 的结果。设 $s_j=(1-p)2^{-j}$，$a_j=\lambda((s_j/2,s_j])$。右边积分有限等价于 $\sum_j a_j/\sqrt{s_j}<\infty$。相应的时间增量 $V_j$ 独立。

若该和有限，则对每个 $\epsilon>0$，由无漂移反射式
$\sum_j\Pr(V_j>\epsilon s_j)<\infty$。用可数多个 $\epsilon\downarrow0$ 得 $V_j/s_j\to0$ 几乎必然。几何求和后
$$
 W(p+s)-W(p)=o(s)\qquad(s\downarrow0)
$$
几乎必然。若该和发散，则由同一反射式
$$
 \Pr(V_j>s_j)=2\Phi(a_j/\sqrt{s_j})-1
 \ge C\min(1,a_j/\sqrt{s_j})
$$
对某个绝对常数 $C>0$ 成立。独立性给出几乎必然无穷多次 $V_j>s_j$。此时 $b(p+s_j)<b(p)$ 在任意近处发生，最小值 $z$ 一定在 $p$ 之后达到。

记 $D_+=\{b(t)>b(p)\ \text{对每个 }t>p\}$。若 $D_+$ 不成立，则存在一个 $p$ 之后的最小值实现点，故 $e_\delta=0$ 对充分小的 $\delta$ 成立。若 $D_+$ 成立，则除了一个零测集，仅需考虑和有限的情况。此时 $b(p+s)-b(p)=s+o(s)$。在任一离开 $p$ 的紧尾区间上，差有严格正下界。故 $e_\delta/\delta\to1$。综上
$$
 e_\delta/\delta\longrightarrow\mathbf1_{D_+}\qquad\text{几乎必然}.
$$

## 3　主项常数

对 (3) 使用支配收敛可得
$$
 C_\nu(p)=\frac4{\sqrt{2\pi}}\,
 \mathbb E\!\left[
 \mathbf1_{D_-}\mathbf1_{D_+}\mathbf1_{\{b(p)>0\}}
 f_a(b(p))\,k_c(1-W(1)-b(p))\right]. \tag{4}
$$
密度在非正参数位置取零。若 (2) 的积分发散则 $D_+$ 概率为零。若积分有限，则在右边各段要求 $V_j\le s_j/8$，如 [647 第 1 节](647-density-positive.md) 可知 $D_+$ 有正概率。同理在 $(0,p]$ 上对删去原子后的参数作二进分段。由于 $L(\nu)<\infty$，事件 $D_-\cap\{b(p)>0\}$ 有正概率。两侧增量独立，且相交时两个密度因子都严格为正，故 (4) 为正，得 (2)。

[下一篇](649-atom-rate.md)把 (1) 用在高斯方向的变化上。这一主项可能为零，所以仍需 [642](642-atom-comparison.md) 和 [643](643-atom-gap.md) 的稀有事件比较。
