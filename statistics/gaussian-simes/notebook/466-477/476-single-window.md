# 476　单段内稀有越界概率的直接证明

2026-12-14。解析证明草稿，待独立复核。采用 [466](466-rare-union.md) 的投影门槛记号。本篇只用 [467](467-residual-scores.md) 的单项估计与下降估计，以及 [306 第 3 节](../305-309/306-smoothed-maximal.md) 的粗尾界。可以在审阅 472、474、475 之前阅读。

## 1　一个组的概率

取 $1\le s<\infty$ 和固定 $A\ge1$，组内总权重为 $\beta$，$S$ 为 $[s,As]$ 内任意非空有限网格上的 $S_{j,\eta}$，固定 $0<\eta\le1/2$。当 $\beta/h\to0$ 时，
$$
 \boxed{\qquad \Pr(S\ge h)\le (C_\eta+o(1))\,\beta/h,
 \qquad C_\eta=(1+\eta)/(1-\eta).\qquad}\tag{1}
$$
误差与 $s$、网格大小、方向选择和维数无关。对原始计数，取第 466 篇的有限见证网格，先令 $\beta/h\to0$，再令 $\eta\downarrow0$，得到
$$
 \Pr(\exists z\in[s,As]:H_j(z)\ge h)\le (1+o(1))\,\beta/h .\tag{2}
$$

## 2　证明

令 $0<\xi<1/2$ 固定。把每档的得分 $S_z$ 截断为 $P_z=\min(\xi h,(S_z-(1-\xi)h)_+)$，令 $A_z=(P_z-\max_{t<z}P_t)_+$，空最大值取零。样本上 $\sum_z A_z\le\xi h$，若 $S\ge h$ 则取等号。每个 $A_z>0$ 的档上，得分至少为 $(1-\xi)h$。因为 $R(z)\ge z$，$T(z)\le z^2/2+\log z+C$，当 $|x|<z/2$ 时 $f_{\eta,z}(x)\le C$。舍去这些投影后仍有
$$
 ((1-\xi)h-C\beta)\Pr(S\ge h)
 \le\sum_i w_i\mathbb E\sum_z \frac{A_z}{\xi h}
               f_{\eta,z}(Z_i)\mathbf1_{\{|Z_i|\ge z/2\}} .\tag{3}
$$

固定 $i$，沿 $Y=V+x a_i$ 翻正 $x=|Z_i|$，正交残差 $V$ 仍独立标准高斯。记 $M$ 为所有本组方向在 $V$ 上的原始全段最大值。残差各投影方差至多 1，因此 $\Pr(M>v)\le e\beta/v$。沿此直线用 467 式 (4) 前的积分估计，对单个门槛在未截断处使用 $S_z\le h$，起点 $S_z(0)\le C_\eta M$。得
$$
 x[-P_z'(x)]_+\le h\,J(M/h),\qquad
 J(u)=\eta^{-1}\int_0^\infty\min(1,C_\eta u e^{-\eta q})\,dq .
$$
$J(u)\to0$ 当 $u\downarrow0$，且 $J(u)\le C'_\eta(1+\log_+u)$。由上述尾界，$M/h\to0$ 依概率，且 $\log_+(M/h)$ 的二阶矩一致有界，故 $\mathbb E J(M/h)=o(1)$。

在 (3) 右侧按各档分别作换元 $d=T(x)-T(z)$。因 $T(|Z_i|)$ 为单位指数变量，换元后的单项函数乘密度至多为 $b_\eta(d)=e^{-d+g_\eta(d)}$。固定 $d,V$，列出 $x_z=T^{-1}(T(z)+d)$ 有定义、$x_z\ge z/2$ 且 $A_z(x_z)>0$ 的各档。它们的 $x_z$ 递增且位于 $[s/2,As+\sqrt{2d_+}]$ 内，因 $T'(x)\ge x$。后一个记录的高度长度至多为它的 $P_z$ 减去前一档在这个新位置的截断得分。求和抵消中间项后，把每一段上前一档得分的下降量按上式积分，即得
$$
 \sum_{\text{所列档}}\frac{A_z(x_z)}{\xi h}
 \le1+\xi^{-1}J(M/h)\log(2A+2\sqrt{2d_+}).
$$
用到了 $s\ge1$。对 $V$ 取期望，再对 $b_\eta(d)$ 积分。此函数总积分为 $C_\eta$，正轴有指数衰减，所以每个 $i$ 的期望至多为 $C_\eta+o(1)$。代入 (3) 并令 $\xi\downarrow0$ 即得 (1)。这个估计对所有 $h>0$ 的统一性来自权重和 $h$ 可同时按比例缩放。

## 3　局部化条件事件

在 [474](474-conditional-union.md) 中，可把 $E_j^+(\epsilon)$ 的门槛限制在 $[s_j/2,2As_j]$，且结论仍然成立。事实上，把得分分成绝对投影小于 $s_j/2$、在 $[s_j/2,2As_j]$ 内、以及高于 $2As_j$ 三部分。前两部分仍按 474 第 2 节处理。在最后一部分，对 $x>2As_j$ 和 $s_j\le z\le As_j$ 有
$$
 f_{\eta,z}(x)\le e^{T(x)-(1-\eta)(T(x)-T(z))}
 \le e^{(1-c_0)T(x)}
$$
对某个绝对 $c_0>0$，因为 $T(x)-T(z)\ge3x^2/8$ 且 $x\ge2$。这批项的最大得分 $R_j$ 满足 $\mathbb E R_j\le C\beta_j e^{-c_1 s_j^2}$，$c_1>0$，用指数边际积分即得。

先取固定 $M>1$。对 $s_j\ge M$ 的组，排除 $R_j>d_j\epsilon/4$ 的概率之和至多 $C_\epsilon e^{-c_1 M^2}$。其余情形下在扩大事件的补集上有 $S_{j,\eta}\le d_j(1-\epsilon/4)$，474 中最后的幂次估计相应调整。对 $s_j<M$ 的组，$f_{\eta,z}(x)\le C_{A,M,\eta}\exp(C_{A,M,\eta}|x|)$，故 $\|S_{j,\eta}\|_2\le C_{A,M,\eta}\beta_j$。取 $p\ge2$，则 $\sum_{s_j<M}\mathbb E(1-D_j)\le C'_{A,M,\eta}\sum_j\beta_j^2=o(1)$。按 474 的次序先令 $\mu\to0$，再令 $\tau\downarrow0,\ p\to\infty$，最后令 $M\to\infty$ 即可。条件概率的平均上界直接来自 (2)，其中段长比为 $4A$。
