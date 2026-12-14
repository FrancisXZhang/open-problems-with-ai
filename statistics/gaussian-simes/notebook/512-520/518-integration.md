# 518　把分歧概率转成比较不等式

2026-12-14。局部证明草稿，待独立复核。完成 [513](513-disagreement.md) 的论证。用 [516](516-witness.md) 选定的 $b,\beta$。本篇用 [517](517-persistence.md) 式 (1)，其余步骤不依赖组间条件独立。

## 1　保留可以沿途回退的未拒绝表

记 $M_\nu=M\cap\{f\le\nu\}$，$\nu\in(0,1/2)$ 固定。在 $M\setminus M_\nu$ 上，至少 $\beta$ 比例的表有余量 $\ge b\nu$。把它们与所有未拒绝表配对，应用 [514](514-radial-gaps.md) 式 (5) 得
$$
 \mathbb E[f\mathbf1_{M\setminus M_\nu}]=o(D).
$$
在 $M$ 上把刚好未拒绝的表与至少 $\beta$ 比例的有余量表配对，用 514 式 (4)，$x=f(Y)$，得到
$$
 \mathbb E\left[\mathbf1_M\Pr_B\{-kf\le\psi_B<0\mid Y\}\right]
        \le C_b kD/\beta . \tag{1}
$$
故在 $M_\nu$ 上只需计入 $\psi_B<-kf$ 的表。为使下步可沿着 $T$ 回退，另抽一张 $T$。因为 $s\ge1/2$，只计入 $T$ 拒绝的情形再乘 2 即为上界。

用 517 的 $t,r,\gamma,Y_v$。删去 $t>\gamma/(1+r)$ 的部分，由 514 式 (5) 代价为 $o(D)$。再删去某个 $0\le v\le t$ 有 $\psi_B(Y_v)\ge-k f(Y)$ 的部分，由 517 式 (1) 代价为 $o(D)$。这里先去掉 $M_\nu$ 限制来估计删除量，随后对 $T,B,\theta,r$ 积分，右端的 $T$ 拒绝和 $B$ 未拒绝的联合概率至多为 $D$。

## 2　一个一维积分

固定 $T,\theta,U$，把 $Y$ 看成 $t$ 的函数。在 $0\le t\le\gamma/(1+r)$ 且 $Y\in M_\nu$ 时定义
$$
 h(t)=\Pr_B\{\psi_B(Y_v)<-k f(Y)\text{ 对全部 }0\le v\le t\mid T,Y\}.
$$
其他位置补零。于是 $h(t)\le f(Y)\le\nu$ 在支集上成立。若 $h(t)>0$，对每个 $0\le v\le t$ 且 $v<k h(t)$，必有 $K_T(Y_v)$。事实上 $0\le\psi_T(Y_v)\le v$，而至少 $h(t)$ 比例的表有 $\psi_B(Y_v)<-k h(t)$，所以可取 $x=h(t)$。

设 $w(t)$ 为给定 $T,\theta,U$ 的 $t$ 密度，$d=\dim H_T$。由 514 式 (2)，在 $0\le v\le t\le\gamma$ 上有 $w(t)\le e^{d\gamma}w(v)$。把 $h(t)>0$ 的位置分为两种。

* $t<k h(t)$ 时，当前位置本身就在 $K_T$ 中，积分贡献至多 $\nu\int\mathbf1_{K_T}w$。
* $t\ge k h(t)$ 时，区间 $[0,k h(t))$ 全在 $K_T$ 中。因此
$$
 h(t)w(t)\le(k^{-1}e^{d\gamma})
            \int \mathbf1_{K_T(Y_v)}w(v)\,dv .
$$
这些 $t$ 的总长度至多为 $\gamma$。

平均得
$$
 \mathbb E[h(t)]\le
  (\nu+\gamma e^{(n+d_0)\gamma}/k)\Pr(K_T). \tag{2}
$$
这里并未假设 $h(t)$ 随 $t$ 单调，也没有对无限多个回退位置分别累加例外概率。

## 3　参数顺序

综上，用 516 式 (1) 得
$$
 L\le C_b kD/\beta+
  2(\nu+\gamma e^{(n+d_0)\gamma}/k)(P+C D)+o(D).
$$
常数 $C$ 可以对充分小的 $k$ 一致取定，由 516 第 2、3 节可见。给定目标系数，先固定足够小的 $k$，再选 $\nu,\gamma$，最后令 $\Delta$ 足够小。于是 $L\le\epsilon(P+D)$。这证明了 513 式 (1)。结论覆盖一组任意多项和固定数目其余单项的情形，整体秩可无界。一般相关下多组同时变化的情形仍需另一种论证。
