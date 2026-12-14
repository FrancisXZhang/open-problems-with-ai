# 524　回退时保留每组的一部分候选成员

2026-12-14。局部证明草稿，待独立复核。用 [523](523-localize-pair.md) 的记号。对固定排列 $\sigma$ 和固定组 $j$，先固定 $T$ 及 $B$ 除第 $j$ 组外的选择 $B_{-j}$。令
$$
 H=\operatorname{span}(T,B_{-j}),\qquad y=P_H Y,\qquad U=Y-y .
$$
条件于 $y$，$U$ 始终是正交补中的标准高斯。在验证概率界时，先按以上方式条件化，不同时条件化 $E_\sigma$。

## 1　每个候选项的标量残差

第 $j$ 组的每个候选 $\ell$ 都可以在给定 $y$ 后调号，使
$$
 X_\ell=\langle u_\ell,Y\rangle=\mu_\ell+s_\ell z_\ell,\qquad
 \mu_\ell=\langle u_\ell,y\rangle\ge0,\quad
 s_\ell=\|P_{H^\perp}u_\ell\|\le\Delta,\quad
 z_\ell=\langle e_\ell,U\rangle .
$$
这里 $e_\ell=P_{H^\perp}u_\ell/s_\ell$，当 $s_\ell=0$ 时取 $e_\ell=0$。因为 $T_j\in H$，残差标准差至多为组内直线距离上界。非零残差的标准化坐标各自为标准正态，彼此可以完全相关。调号不改变任何双侧 p 值和子空间。

记 $Z=z_{p^\sigma_j}$ 和 $a'=z_{(1+\alpha_1)/2}>0$。该组基础区间是 $|X_\ell|<Z$，收紧的区间是 $|X_\ell|<z_{p^\sigma_j+2kR}$，后者的半宽仍至少为 $a'$。我们把基础区间内满足下列任一条件的成员称为例外。
$$
 s_\ell z_\ell>a'/4,\qquad X_\ell<-a'/4 .
$$
记例外成员的总组内比例为 $b_j$。对固定 $y$，
$$
 \mathbb E_U b_j\le C e^{-c/\Delta^2}\mathbb E_U a_j . \tag{1}
$$
第一种例外只可能在 $\mu_\ell<Z$ 时出现，此时基础区间对于残差包含 $(-Z,0)$，概率有固定正下界。第二种要求 $s_\ell z_\ell<-\mu_\ell-a'/4$。基础区间包含残差区间 $(-\mu_\ell-a'/8,-\mu_\ell)$。把左尾积分向右平移 $a'/8$ 两次，各次密度比都给出指数因子，故左尾概率至多为该小区间概率的 $C e^{-c/s_\ell^2}$ 倍。零残差没有例外。按 $\pi_\ell$ 求和即得 (1)。

## 2　用组内排序保留候选

固定 $0<\omega<c_*/4$。先从 $E_\sigma$ 中删去 $b_j>\omega a_j$ 的情形。其概率至多为 $C\omega^{-1} e^{-c/\Delta^2}D$。事实上，只保留 $T$ 拒绝、$B_{-j}$ 落在各自基础区间这两个对 $y$ 可见的条件，抽到的 $B_j$ 落在基础区间的概率贡献至多为
$$
 \mathbb E_U[a_j\mathbf1_{\{b_j>\omega a_j\}}]
 \le\omega^{-1}\mathbb E_U b_j.
$$
再用 (1) 并对 $y,T,B_{-j}$ 积分。将 $a_j$ 补上就要求 $B$ 全表落在指定排列的基础区间内，蕴含 $B$ 未拒绝。

令 $i=B_j$。再删去当前 $i$ 在收紧区间内、但收紧区间中满足 $|z_\ell|\ge|z_i|$ 的成员总比例小于 $2\omega a_j$ 的情形。对每个固定的 $Y,T,B_{-j}$，这样的 $i$ 的总比例至多 $2\omega a_j$。这是把收紧区间中的成员按 $|z_\ell|$ 从大到小排序得到的，并列的成员整批计入。这里的排序和收紧区间均不依赖 $i$ 的抽取。仍保留 $T$ 拒绝及 $B_{-j}$ 在基础区间内，故本次损失至多为 $2\omega D$。

对每个组都这样删去例外后，第 $j$ 组至少有 $\omega a_j$ 比例的成员 $\ell$ 当前落在收紧区间、满足 $|z_\ell|\ge|z_i|$ 且不是第 1 节的例外。

## 3　这些成员沿途都保留

在 [523](523-localize-pair.md) 式 (4) 下，令 $\gamma$ 足够小，使 $2\sqrt{A\gamma}<a'/2$。写 $h=1-e^{v-t}$，$0\le h\le t$。由于 $H_{TB}$ 是把 $e_i$ 加入 $H$ 得到的，
$$
 X_\ell(Y_v)=X_\ell-h(\mu_\ell+s_\ell\langle e_\ell,e_i\rangle z_i).
$$
括号内绝对值至多 $2r$。沿途减去的量绝对值至多 $2tr\le2\sqrt{A\gamma}<a'/2$。又因 $X_\ell\ge-a'/4$，不会从下端离开收紧区间。若 $X_\ell\le a'/2$，也不会从上端离开。若 $X_\ell>a'/2$，则
$$
 \mu_\ell+s_\ell\langle e_\ell,e_i\rangle z_i
 \ge\mu_\ell-|s_\ell z_\ell|
 =X_\ell-2\max(s_\ell z_\ell,0)\ge0 .
$$
所以上端同样安全。以上用的都是终点 $Y$ 所确定的收紧区间。

因此对每个 $0\le v\le t$，所有组都至少有 $\omega m$ 比例满足 $p_\ell(Y_v)>p^\sigma_j+2kR(Y)$。由 $\omega m\le R(Y)$ 和 [522](522-marginal-scale.md) 的定义，
$$
 R(Y_v)\ge\omega m . \tag{2}
$$
对固定排列，全部 $n$ 组的删除损失合计至多 $n(2\omega+C\omega^{-1} e^{-c/\Delta^2})D$。
