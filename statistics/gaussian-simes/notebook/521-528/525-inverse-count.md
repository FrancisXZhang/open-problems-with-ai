# 525　回退的逆像权重

2026-12-14。局部证明草稿，待独立复核。固定 [523](523-localize-pair.md) 的排列 $\sigma$。一张表 $B$ 的抽样权重写成 $\pi(B)=\prod_j\pi_{B_j}$。回退 $Y\mapsto Y_v$ 随 $B$ 改变。积分时，每条路径将分摊一个 $1/m(Y)$ 的因子。本篇控制它在同一终点的总和。

## 1　预先扩大一维区间

固定 $T,B_{-j}$，用 [524](524-forward-count.md) 的 $H,y,U,\mu_\ell,s_\ell,z_\ell,X_\ell,Z$。给定 $y$ 时，表 $T$ 的参数 $t$ 也已确定。只考虑 $0<t\le\gamma\le1/2$。定义
$$
 a_j^*(Y)=\sum_{\ell\in C_j}\pi_\ell
 \mathbf1\left\{
 \mu_\ell\le Z+s_\ell\sqrt{A/t},\quad
 |X_\ell|\le Z+2s_\ell\sqrt{At}
 \right\}.
$$
零残差时第二个条件改成 $|X_\ell|<Z$。这项约定排除落在端点的确定性投影。对某个只依赖固定参数和 $A$ 的 $C_A$，
$$
 \mathbb E_U a_j^*(Y)\le C_A\mathbb E_U a_j(Y). \tag{1}
$$
若 $\mu_\ell\le Z$ 且残差非零，基础概率至少为 $\Pr(-a'<N<0)>0$，其中 $N$ 为标准正态。若 $\mu_\ell>Z$ 且第一条件成立，令
$$
 q=(\mu_\ell-Z)/s_\ell\le\sqrt{A/t},\qquad u=2\sqrt{At}.
$$
基础概率为 $\bar\Phi(q)-\bar\Phi(q+2Z/s_\ell)\ge(1-e^{-2(a')^2})\bar\Phi(q)$，由平移积分、$Z\ge a'$ 及 $s_\ell\le1$ 得到。扩大后的概率至多为 $\bar\Phi(q-u)$。正态风险率 $\phi(x)/\bar\Phi(x)$ 在 $x\le q$ 上至多 $C(1+q)$，对 $x\ge0$ 只需在 $[x,x+1/(1+x)]$ 上给尾积分取下界，负半轴直接有界。因此比值至多为
$$
 C\exp\{C u(1+q)\}\le C\exp\{C(2\sqrt A+2A)\}.
$$
零残差情形直接成立。各项加权相加证明 (1)。

给定 $J>0$，在 523 式 (4) 保留的事件中，删去任一组 $a_j^*>J a_j$ 的情形。对固定排列，损失至多为 $n C_A D/J$。证明与 524 式 (1) 后的计数相同。$T$ 拒绝、$0<t\le\gamma$ 及 $B_{-j}$ 的基础区间条件都是 $y$ 的函数，且
$$
 \mathbb E_U[a_j\mathbf1_{\{a_j^*>J a_j\}}]
       \le J^{-1}\mathbb E_U a_j^*.
$$
这里去掉了 $tr^2\le A$ 的限制才应用 (1)，因 $r$ 可以依赖 $B_j$。

## 2　固定回退终点，改变一组代表

设 $\mathcal E_\sigma$ 是做完 523、524 和上节删除后保留的事件。固定 $T$、终点 $Y'$ 和 $0<v<t\le\gamma$，设表 $T$ 在 $Y'$ 上的对数半径参数为 $v$。对每张表 $B$，唯一可能的原点为
$$
 Y^B=Y'+(e^{t-v}-1)P_{H_{TB}}Y'.
$$
称满足 $(T,B,Y^B)\in\mathcal E_\sigma$ 的 $B$ 为可用表。还可对可用表加任意进一步限制。下文所有 $a_j$、$m$ 均针对同一指定排列。

对某组 $j$ 固定 $B_{-j}$，只在可用表中改变第 $j$ 位。记可用指标集为 $S$，写 $Y^i$ 表示选择 $i\in S$ 的原点。各原点到 $H$ 上的投影相同，都是 $y=e^{t-v}P_HY'$。在该公共 $y$ 下作 524 的调号，所有候选的残差方向与均值在不同原点间相同。

任取 $i,\ell\in S$。记 $z'_i=\langle e_i,Y'\rangle$。按照原点公式和 $tr^2\le A$，
$$
 |z'_i|\le e^{v-t}\sqrt{A/t},\qquad
 |z'_\ell|\le e^{v-t}\sqrt{A/t}.
$$
每个界都使用对应指标自己的可用表。将两原点的投影相减，得
$$
 \begin{aligned}
 |X_\ell(Y^i)-X_\ell(Y^\ell)|
 &=s_\ell(e^{t-v}-1)
      |\langle e_\ell,e_i\rangle z'_i-z'_\ell|\\
 &\le 2s_\ell(1-e^{v-t})\sqrt{A/t}
 \le 2s_\ell\sqrt{At}.
 \end{aligned}
$$
即使 $e_i=0$ 或 $e_\ell=0$，公式也成立。由于 $\ell$ 在自己的原点属于基础区间，$|X_\ell(Y^\ell)|<Z$，同时 $\mu_\ell\le Z+s_\ell\sqrt{A/t}$。因此 $S$ 的每一个成员在 $Y^i$ 都计入 $a_j^*(Y^i)$。特别地，对所有 $i\in S$，
$$
 \sum_{\ell\in S}\pi_\ell\le a_j^*(Y^i)\le J a_j(Y^i).
$$
若 $S$ 非空，除以其总权重后求和即得 $\sum_{i\in S}\pi_i/a_j(Y^i)\le J$。空集时左边为零。

## 3　合并各组

使用 $1/\min_j a_j\le\sum_j 1/a_j$，每一项只需固定其他组，对它们的抽样权重取平均。因此
$$
 \boxed{\qquad \sum_{B\text{ 可用}}\frac{\pi(B)}{m(Y^B)}\le n J .\qquad} \tag{2}
$$
这个结论在各组的剩余变量任意依赖时成立。分母若改成各组比例的乘积，仅从上述单组估计推不出这个结论。
