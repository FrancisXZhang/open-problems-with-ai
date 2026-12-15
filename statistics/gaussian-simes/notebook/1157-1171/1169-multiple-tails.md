# 1169　多个集中组和任意权重的有限个外部项，低水平

2026-12-15。解析证明草稿，待独立复核。沿用 [1168](1168-multiple-means.md) 的分组和成功门槛 $z(q)$，改为 $\alpha\to0,\ a=z(1)\to\infty$。本篇不要求外部总权重趋零。要求不同组的任意两项、任一组员和任一外部项的相关绝对值至多为固定 $h<1$。外部项之间可以任意相关。每组总权重至少为固定 $\mu>0$，组内调号后直径趋零。

## 1　选择组内代表

按 [1098](../1098-1107/1098-group-radius.md) 在每组选择半径 $u_D$ 及代表成员 $X_D$，本篇用这些代表定义 $F_X$。令
$$
 \begin{aligned}
  &\eta=(1-h)^2/1000,\quad \tau=1-\eta,\quad \sigma=\eta/100,\quad
    T=(1+2\eta)a,\qquad q_0=G(T)/\alpha,\\
  &U=\sum_D u_D,\quad H_i=Z_i-X_D\ (i\in D),\quad
                          L=\sum_D\sum_{i\in D}w_i |H_i|.
 \end{aligned}
$$
最终组内任意一对的 $\sqrt{1-\rho_{ij}^2}\le\sigma$，且 $\sum_{D,i\in D} w_i\operatorname{sd}H_i\le3U$。记 $A_D$ 为只用该组内与 $X_D$ 同号的成员成功，$A_D^*=\{|X_D|\ge z(w_D)\}$。由 1098 式 (3)，
$$
       S_D=\Pr(A_D^*)-\Pr(A_D)
           \ge(\mu/25)\alpha u_D e^{-20\sigma^2a^2}.                 \tag{1}
$$
记
$$
           \Omega=\mathbf1_F-\mathbf1_{F_X}
                  -\sum_D(\mathbf1_{A_D}-\mathbf1_{A_D^*}).
$$
将证 $\mathbb E\Omega\le\frac12\sum_D S_D$ 最终成立，从而得到
$$
                    \Pr(F)\le\Pr(F_X)-\tfrac12\sum_D S_D.            \tag{2}
$$

## 2　哪些旧估计仍可使用

令 $D_B$ 表示至少有一个外部项绝对值达到 $a$。在 $D_B^c$ 上，两个检验中所有成功集都只用组内成员。此处有
$$
  \mathbb E[\Omega\mathbf1_{D_B^c}]
       \le C e^{-90\eta a^2}\left(\sum_D S_D+\alpha U\right).         \tag{3}
$$
说明对这个区域使用 [1099](../1098-1107/1099-isolated-crossings.md) 至 [1101](../1098-1107/1101-missing-crossings.md) 的细节。按达到 $\tau a$ 的代表数量分开。至多一项时，1099 第 3 节逐样本用 $\mathbf1_{F\setminus A_D}$ 作上界，$D$ 是唯一达到的组或在没有时预先指定。至少两项时，1101 第 1 节逐样本用 $\mathbf1_{F\setminus F_X}$ 和各组 $\mathbf1_{A_D^*\setminus A_D}$ 作上界，后者另有一项代表达到 $\tau a$。这些上界均非负。取各自仅用大组、仍按原权重的事件后，可以去掉 $D_B^c$ 再求上界。1099 式 (3) 至 (5)、[1100](../1098-1107/1100-joint-crossings.md) 式 (1)、1101 式 (2) 所用的质量限制只有组重至少 $\mu$ 和合计至多 1。特别地，所有门槛仍至少为 $a$，$z(w_D)\le(1+\eta/4)a$，$q_0^{-1}\le C e^{3\eta a^2}$，未重新归一化组权重。于是得 (3)。

在 $D_B$ 上仍有
$$
 \Omega\le\mathbf1_{F\setminus F_X}+\sum_D\mathbf1_{A_D^*\setminus A_D}.
$$
各差集 $A_D^*\setminus A_D$ 与 $D_B$ 相交时，固定该组和一个达到 $a$ 的外部项，按 [1147 第 1 节](../1143-1156/1147-exterior-tails.md) 使用 1101 式 (2)。故其合计代价满足 (3) 的上界。现在只剩 $\Pr(F\setminus F_X,D_B)$。

## 3　至少有一项外部观测偏大

在 $F\setminus F_X$ 上，取一个成功集，外部部分记为 $Q$，组内成员对它贡献原权重 $p>0$，总权重 $q=p+w(Q)$，原门槛 $z=z(q)$。此节中符号 $z$ 单独出现时表示该数值。每个 $x_D=|X_D|<z(w_D)\le(1+\eta/4)a$。若 $z>T$ 或所有 $x_D<\tau a$，则所有入选组员均满足 $|H_i|\ge\eta z/4$。用 [1143 第 2 节](../1143-1156/1143-exterior-cutoffs.md) 的尾估计，权重取原组内成员的 $w_i$，总和至多为 1。该节只需 $Q$ 单独失败以及入选组内部分占比小于等于相应的尾和，同 1168 第 3 节。取尾部起点 $a$，得 $C\alpha U e^{-10a^2}$。其余情形有
$$
       z\le T,\quad q\ge q_0,\qquad
        \exists\,D:\ x_D\ge\tau a,\qquad
        \exists\,j:\ |Y_j|\ge a .
$$

令 $\lambda(a)=g(a)/G(a)$，$\xi=\mu/(2\lambda(a))$，选出 $x_D\ge z-\xi$ 的组。若选出了组，令 $u$ 为所选组的总权重加 $w(Q)$。由 1100 第 1 节，所有选中组的代表及 $Q$ 内的外部项均有绝对值至少 $z(u)-C L$。为核查，记 $l$ 为各选中组舍去的总权重，$p'$ 为未选中组入选总权重。则 $p'\le L/\xi$，且
$$
                 z\ge z(u)+l/\lambda(a)-p'/(\mu\lambda(a)).
$$
每个选中组内入选比例 $v_D$ 至多 $1/2$ 时直接用选组条件，否则在入选项中取平均，均有 $x_D\ge z-2\xi(1-v_D)-2L/\mu$。因 $2\xi(1-v_D)\le l/\lambda(a)$，得所称下界。外部项直接用 $|Y_j|\ge z$。$F_X$ 失败迫使这些坐标中至少有一个绝对值落在
$$
                           [z(u)-C L,\ z(u)).                        \tag{4}
$$
若该坐标是组代表，就把它与任一达到 $a$ 的外部项配对。若它是外部项，就与任一选中组的代表配对。选中组均有 $x_D\ge\tau a$ 最终成立。

若没有选出组，$L\ge\xi p$。当 $p\ge q_0/2$ 时便有 $L\ge\xi q_0/2$。若 $p<q_0/2$，则 $w(Q)\ge q_0/2$，且 $Q$ 单独失败，故某个 $j\in Q$ 满足
$$
        z(w(Q))-C L/q_0\le z\le |Y_j|<z(w(Q))\le2a .                 \tag{5}
$$
用了 $z(w(Q))-z\le p/(a w(Q))$ 和 $1/(a\xi)\le4/\mu$。同样将该项与一项达到 $\tau a$ 的代表配对。

## 4　二维积分合计

每对均为一项代表 $X_D$ 和一项外部观测 $Y_j$。在 $x_D\ge\tau a,\ |Y_j|\ge a$ 上，二元密度至多为
$$
   C a\alpha e^{-200\eta a^2}
                      \exp[-(Y_j^2-a^2)/(2(1+h))].
$$
按 1147 第 3 节向这两个坐标投影，在 $x_D\le(1+\eta/4)a$ 内，
$$
         L\le C(a+|Y_j|)U+K',\qquad \mathbb E K'\le C U ,
$$
其中 $K'$ 与这对坐标独立。若 (4) 限制代表，先固定 $Y_j,K'$ 以此上界放宽区间，再对代表积分。此处 $Y_j$ 可以无界，显示的尾因子可积。若 (4)、(5) 限制外部项，用 $|Y_j|\le2a$ 后取外部项的区间长度上界，另一坐标总长 $O(a)$。若 $L\ge\xi q_0/2$，则对任一可用的代表与外部项之对，用 $\mathbf1\le 2[C(a+|Y_j|)U+K']/(\xi q_0)$ 在该事件上成立，再在上述整个区域积分。有限并集、$q_0^{-1}\le C e^{3\eta a^2}$ 和固定次数多项式都可吸收，得到
$$
                  \Pr(F\setminus F_X,D_B)\le C\alpha U e^{-100\eta a^2}.
$$
结合 (3) 与第 2 节，由 (1) 及 $20\sigma^2<\eta$，最终 $\mathbb E\Omega\le\frac12\sum_D S_D$，即 (2)。若 $U=0$ 各组内部完全重合，事件相同。整个比较不要求外部项两两分离。
