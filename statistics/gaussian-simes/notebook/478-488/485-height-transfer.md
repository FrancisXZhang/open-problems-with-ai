# 485　对公共高度积分，替换一段的首次越界

2026-12-14。解析证明草稿，待独立复核。沿用 [483](483-first-partition.md) 和 [484](484-selected-charge.md)。$U(u)$ 表示本段以前全部网格点的全体软得分均小于 $u$，即 $\tau\ge a$。$D_0$ 与 $u$ 无关且如第 484 篇。期望与概率包含公共高度 $u$。

**一段的结论。** 若 $[a,b)$ 为任一段，则
$$
 \boxed{\quad
 \Pr\{\tau\in[a,b),Y\in D_0,\mathcal G\}
 \le\mathbb E\left[\mathbf1_{U(u)}\mathbf1_{D_0}
             \frac{B_{J,a}}{l-C_{R_0,a}}\right]
 +C\epsilon^2\beta_J+o(1)\beta_J+C_\epsilon a^{-5}.
 \quad}\tag{1}
$$
分式只在 $D_0$ 上使用。$o(1)$ 以 $A\to\infty$ 计，对各段一致，$C$ 不随 $\epsilon$ 变化。空段或 $J$ 为空时左侧为零。以下设两者非空。

## 1　沿投影逐点换元

对左侧每个首次越界用 484 式 (3) 分配。对固定 $i\in J$ 除去 $w_i$，按整体变号翻正 $Z_i$，得 $Y_x=V+x a_i$，$x=|Z_i|$ 与正交补标准高斯 $V$ 独立。网格点依序记为 $t_n$，只列本段。把各项中的 $x$ 分别换成 $y=T(x)-t_n$，写 $x_n=z(t_n+y)$。由指数边际和 $T$ 凸，$Q_i(t_n)/w_i$ 乘换元密度至多为
$$
 b_\eta(y)=\exp(-y-(-y)_+/\eta),\qquad
 \int_{\mathbb R} b_\eta(y)\,dy=(1-\eta)^{-1}.
$$
$y<-a/2$ 的部分在换元前即可去掉，因为
$Q_i(t_n)/w_i\le\exp(b-a/(2\eta))$，原位置同一 $u$ 至多选一个 $n$，且由 484 式 (2) 分母至少为 $\epsilon h$。这部分的代价为 $o(1)$。

余下的量至多为
$$
 \int_{-a/2}^\infty b_\eta(y)\,
 \mathbb E_V\frac{1}{\epsilon h}\int_{u_-}^{u_+}
 \sum_n
 \frac{\mathbf1_{\{\tau(Y_{x_n},u)=t_n\}}
       \mathbf1_{\{Y_{x_n}\in D_0,\ \mathcal G(Y_{x_n},u),\
                         i\in J'(t_n,Y_{x_n})\}}}
      {l_0-S_F(t_n,Y_{x_n})}\,du\,dy .\tag{2}
$$
指示为零时不计算分式。每个样本条件均在原选取位置施加。换元后 $x_n$ 不同，不能再假定各个 $n$ 使用的高度区间互不相交。

## 2　高度长度的上界

令 $M_0=\mathcal M(V)$，$I_0=1+\log_+(2M_0/h)$。由 479 式 (5) 有 $\mathbb E I_0\le C$。对各个网格点 $s$，令
$$
 P_s(x)=\min\{\epsilon h,(S(s,Y_x)-u_-)_+\}.
$$
沿该直线几乎处处有
$$
 [-P_s'(x)]_+\le C h I_0/(\eta x),\qquad x>0 .\tag{3}
$$
这是 [331 第 3 节](../331-339/331-terminal-window.md) 的估计。具体地，只在得分小于 $h$ 的未截断处计算。对每个有负导数的项，其残差绝对值等于投影绝对值加 $r_{ij}x$。其中 $r_{ij}xR(z(s))\ge c$ 的项总得分至多 $2M_0e^{-c}$。若投影已低于门槛，这一步也可由
$$
 Q_j(s,Y_x)/w_j
 \le e^s\exp[-(s+c-T(|\langle a_j,V\rangle|))_+/\eta]
$$
及 482 第 1 节的单向积分直接得到。以上不等式用 $T$ 在 $z(s)$ 的切线下界。对 $\min(h,2M_0e^{-c})$ 在 $c\ge0$ 上积分给出 (3)。

固定 $y,V$。若只保留 (2) 中有正长度的任意一些下标，记第一个位置为 $x_{n_1}$，最后为 $x_{n_p}$，顺序递增。设
$$
 P_{\rm old}(x)=\max_{s\text{ 在此前各段}}P_s(x),
$$
空最大值取零。第一次可用的长度至多 $P_{t_{n_1}}(x_{n_1})-P_{\rm old}(x_{n_1})$。以后每次至多为该次的 $P_{t_{n_j}}(x_{n_j})$ 减去上一次的 $P_{t_{n_{j-1}}}(x_{n_j})$。原因是更早的所有网格点都没有达到同一 $u$。只对正长度项写此差，故差非负。求和并对不相交的位移积分 (3)，得到
$$
 \text{总长度}\le\epsilon h-P_{\rm old}(x_{n_1})
          + C h I_0\eta^{-1}\log(x_{n_p}/x_{n_1}).\tag{4}
$$
无贡献时长度为零。$y\ge-a/2$ 时对数至多 $C_d a^{-d}$，用 $z'(t)\le1/z(t)$ 和 $z(t)^2\ge t$。因此 $|y|>\log a$ 在 (2) 中的贡献为 $o(1)$，用分母下界及 $b_\eta$ 的尾积分。

## 3　把旧事件带到同一位置

另独立抽单位指数 $E$ 与标准正态 $N$，令
$$
 r=p z(a+E)+\sigma N,\qquad x_+=z(b+\log a).
$$
使用 482 的 $p,\sigma,L$。若 $|y|\le\log a,\ E\le\log a,\ |N|\le\log a$，则
$$
 0<r\le z(a-\log a)\le x_n\le x_+,\qquad
 x_+-r\le C L/\sqrt a,\quad \log(x_+/r)\le C L/a .
$$
因 $b-a=o(L)$、$\sqrt L\log a=o(L)$ 且 $(1-p)z(a)$ 与 $L/\sqrt a$ 同阶。$E,N$ 的例外独立于原来的 (2)，由 (4) 代价为 $o(1)$。

若有贡献位置在 $D_0$ 而 $Y_r\notin D_0$，由 [432 第 2 节](../428-438/432-reverse-step.md) 的凸截面比较，对固定的上述 $r$，这种 $V$ 的概率至多 $(x_+-r)\log(2)/x_+=o(1)$。这里允许有贡献的位置依赖 $V,u$。确实 $q(s)=\Pr_V(\exists x\le s:V+x a_i\in D_0)$ 对数凹，$q(0)\ge q(x_+)/2$ 由对称性得。区间截面在 $r$ 之后才进入的概率至多 $q(x_+)-q(r)$，由凹性即得。用 (4) 的粗界及分母下界，代价仍为 $o(1)$。

在 $Y_r\in D_0\cap\Omega_a$ 时，对 (2) 中所有非零项用 484 式 (4) 换成共同分母 $l-C_{R_0,a}(Y_r)$。由 (3)，
$$
 P_{\rm old}(x_{n_1})\ge P_{\rm old}(r)
                       - C h I_0\eta^{-1}\log(x_{n_1}/r).
$$
有限最大值也满足这个单向差分界。因此 (4) 除以 $\epsilon h$ 后至多为
$$
 \frac{\epsilon h-P_{\rm old}(r)}{\epsilon h}
     + C I_0 L/(\epsilon\eta a)
 =\mathbb E_u\mathbf1_{U(u)}(Y_r)+ C I_0 L/(\epsilon\eta a).
$$
第二项除以分母再取期望为 $o(1)$。在 $Y_r\in D_0\setminus\Omega_a$ 时只用 (4) 的粗界和原分母下界。放宽 $E,N$ 与 $y$ 的范围，(2) 至多为
$$
 \frac{1}{1-\eta}\mathbb E_{V,E,N,u}
 \left[\frac{\mathbf1_{U(u)\cap D_0}(Y_r)}{l-C_{R_0,a}(Y_r)}
 +\frac{\mathbf1_{D_0\setminus\Omega_a}(Y_r)}{\epsilon h}\right]+o(1) .
$$

## 4　合并下标

对任意非负偶函数 $f$，正态回归和两尾的对称性给出
$$
 \mathbb E_{V,E,N}f(Y_r)=
 \mathbb E_Y[f(Y)e^a\Pr\{|p Z_i+\sigma N'|\ge z(a)\mid Y\}],
$$
其中 $N'$ 为独立标准正态。乘回 $w_i$ 并对 $i\in J$ 求和得到 $B_{J,a}$。第二项在 $D_0$ 上由 $B_{J,a}\le C_{I,a}<k$ 及 $\Pr(\Omega_a^c)\le C a^{-5}$ 处理。第一项用 $\mathbb E B_{J,a}=\beta_J$ 和分母至少 $2\epsilon h$，把系数 $(1-\eta)^{-1}$ 改为 1 的损失至多 $C\epsilon^2\beta_J$。这证明了 (1)。
