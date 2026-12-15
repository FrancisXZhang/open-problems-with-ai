# 1083　每组同号规则的余量，按组内权重归一化

2026-12-15。解析证明草稿，待独立复核。沿用 [1082](1082-reference-shift.md) 的独立组、调号、$F,F_0,k,c,g_D,\sigma,W$。组权重满足 $g_D\ge1/M$，$M\ge1$。记 $0<\alpha\le\beta<1,\ 0<a_0\le G^{-1}(\beta),\ a=G^{-1}(\alpha),\ s=a/a_0,\ \eta=(1-c)/\sigma$。本篇的 $a$ 始终为全系统显著性水平对应的门槛。

## 1　结论

取 $a_0<U<B$，$\mu>0,\ 0<L\le\lambda(a_0)$。用 [1078 第 2 节](../1074-1081/1078-group-shares.md) 的 $J,K,\kappa=(\eta B)^2/2$。另记 $I(y)=\phi(\Phi^{-1}(y))$，两端取零，设
$$
 \begin{aligned}
  R(u)&=\left[\bar\Phi(\eta u)-M G(u)/G(a_0)\right]_+,\\
  T&=\frac{K}{2\phi(0)}\int_U^B I(R(u))\,du,\qquad
  P=(a_0 c/\sigma)^2,\\
  E&=\frac{\sigma}{a_0c^2}
          (\lambda(a_0)+k g(0)/c)e^{-P/2}.
 \end{aligned}
$$
若
$$
 \boxed{\quad U^2(1-\eta^2)\ge a_0\lambda(a_0),\qquad
       P\ge2+(\eta B)^2,\qquad (1-\beta)\min(J,T)>E,\quad} \tag{1}
$$
则
$$
 \alpha-F\ge
   \alpha W\,s^{-2}e^{-\kappa(s^2-1)}
                       \big((1-\beta)\min(J,T)-E\big). \tag{2}
$$
特别地，各组的检验项数、秩与最小单项权重不受限制。若某组秩大于 1，则 $W>0$，不等式严格。若所有组秩为 1，则合并组内相同的 p 值后是独立均匀项，取等号。

## 2　强制一组入选时，其他组至多分去多少

固定组 $D$，记 $V$ 为将其全部强制入选后，仍要求各外部组内同号，所能达到的最大总权重。这里强制组不需通过任何门槛，$g_D\le V\le1$。对每个组外标签 $j$，令 $Q_j^*$ 为包含 $j$ 的此类成功集合的最大**质量**，即相应总权重乘 $\alpha$。无此集合时取零，以下零分母的份额均为零。任取一个达到 $V$ 的集合，其中组外成员的 $Q_j^*$ 都等于 $\alpha V$。因此
$$
               1-\frac{g_D}{V}\le\sum_{j\notin D}\frac{\alpha w_j}{Q_j^*}.
$$
对每个 $j$ 分解本组的高斯变量，给定 $Z_j$ 的符号、其余组的观测及本组相对 $Z_j$ 的残差。因组内相关均为正，同号规则中包含 $j$ 的每个候选集随 $|Z_j|$ 增大保持成功，其他组的条件固定。首次成功点 $X_j^*$ 满足 $Q_j^*(X_j^*)\ge G(X_j^*)$。对 $|Z_j|$ 的密度 $g$ 积分即得 $\mathbb E(1/Q_j^*)\le1$。这也适用于强制组占正权重的情形。于是
$$
                        \mathbb E(g_D/V)\ge1-\alpha(1-g_D)\ge1-\beta . \tag{3}
$$
这里采用 [144](../142-181/144-compatible-sets.md) 的最大集合比较，未用一般的双侧 Simes 猜想。

## 3　同号规则的条件份额

恢复全部检验。对每个 $i\in D$，令 $Q_i$ 为包含 $i$ 的同号成功集的最大质量，无此集合则为零。任一达到最大质量的同号成功集，其中每个成员的 $Q_i$ 都等于该质量。由此
$$
             F_0\le\alpha\sum_i w_i\mathbb E(1/Q_i).
$$
固定 $D$ 的外部数据。按 1078 的方法写 $x=|Z_i|$，同时按其符号翻转本组。组内候选成员均须正向达标。给定残差后记 $X$ 为首次正向成功位置，令
$$
       D_i=1-\mathbb E_D(1/Q_i)
          =\mathbb E_{\rm res}\left[1-\int_X^\infty
                        \frac{g(x)}{Q_i(x)}\,dx\right]\ge0 .
$$
$\mathbb E_D$ 只对本组积分。$Q_i(x)$ 不减且不超过 $q_*=\alpha V$，$X\ge G^{-1}(q_*)\ge a$。外部标签虽然也受同号限制，但每一候选集的组外资格完全固定。扩张残差空间时保持同一外部选择。向已成功的集合添加本组正向成员时，同样可以保留全部外部成员。因此 1078 第 2 节的三个步骤在此仍成立，均不需要最大集合唯一。特别地，取组内 $X$ 的任一中位数 $b$。

当 $b\le sB$ 时，用该篇式 (2)，取 $S=s$，得到
$$
         D_i\ge J s^{-2}e^{-\kappa(s^2-1)}
                            \sum_{j\in D}(w_j/V) l_{ij}. \tag{4}
$$

当 $b\ge sB$ 时，令 $L_i(t)=\Pr_D(X\le t)$。只看 $x=t$ 时达到正向门槛 $t$ 的本组成员，设其权重之和为 $A(t)$。其中必有 $i$。若 $A(t)\ge G(t)/\alpha$，则这些成员单独就已成功。由 $A(t)\le g_D$ 且 $\mathbb E_D A(t)\ge g_D\bar\Phi(\eta t)$，
$$
     L_i(t)\ge \frac{\mathbb E_D A(t)-G(t)/\alpha}{g_D}
                \ge\bar\Phi(\eta t)-M G(t)/\alpha.
$$
取 $t=su,\ U\le u\le B$。由 [1066 式 (4)](../1063-1073/1066-entry-range.md) 的尾比比较和 (1) 的首个条件，
$$
      L_i(su)\ge s^{-1}e^{-\kappa(s^2-1)}R(u) .
$$
该比较将 $G(su)/G(sa_0)$ 与 $\bar\Phi(\eta su)$ 同时缩放，在第一项前乘常数 $M$ 不改变方向。对 $su<b$ 有 $L_i(su)\le1/2$。按 [1064 式 (3)](../1063-1073/1064-entry-spread.md) 的第二个积分下界，利用 $I$ 在 $[0,1/2]$ 上递增且凹，
$$
        D_i\ge \frac{K}{2\phi(0)}\int_{sU}^{sB} I(L_i(t))\,dt
                     \ge T e^{-\kappa(s^2-1)} .
$$
因为 $\sum_{j\in D}(w_j/V)l_{ij}\le g_D/V\le1$，两种情形都可用 (4) 右侧把 $J$ 换为 $\min(J,T)$。

## 4　合计

按 (3) 对外部数据取期望，乘 $\alpha w_i$ 后求和，
$$
       \alpha-F_0\ge
        \alpha(1-\beta)\min(J,T)s^{-2}e^{-\kappa(s^2-1)}W .
$$
由 1082 式 (1)，$\lambda(a)/a\le\lambda(a_0)/a_0$，而且 $P/2\ge1+\kappa$，故
$$
       F-F_0\le\alpha W E e^{-P(s^2-1)/2}
           \le\alpha W E s^{-2}e^{-\kappa(s^2-1)}.
$$
两式相减证明 (2)。这里两边的 $W$ 完全相同，允许任何组逼近秩 1。
