# 1160　中心区间很窄时，用始终落在两道门槛之间的一项补足余量

2026-12-15。解析证明草稿，待独立复核。保持 [1157](1157-logarithmic-weights.md) 与 [1158](1158-pair-reserve.md) 的反证序列。这次假设 $0<a\le\beta^{1/8}$，将证最终
$$
                         B_0<\beta^{1+1/16}.                         \tag{1}
$$
假设沿子列有 $B_0\ge\beta^{1+1/16}$。取同类一对 $i,j$ 使
$$
       d_{ij}+a|r_i-r_j|\ge B_0/2,\qquad |r_i|\le|r_j|.
$$
令 $\delta=\beta^{4/3}$，有 $\delta=o(B_0)$ 且 $\delta=o(t_i)$，因 $t_i\ge\beta\xi$。

## 1　条件于 $X=a$ 时跨过中心边缘的概率

写 $W_l=r_l a+\sigma_l V_l$，与 [1159](1159-band-refinement.md) 相同。断言
$$
  \Pr\{|W_i|<a,\ a+2\delta<|W_j|<a+t_i/2\}
       \ge c_1\min(a,B_0)\min(1,t_i/B_0).                            \tag{2}
$$
对 $W_j$ 作回归
$$
      W_j=u W_i+v a+\sigma_j d_{ij} N,\qquad
      u=\sigma_j\rho'_{ij}/\sigma_i,\qquad v=r_j-u r_i,
$$
$N$ 为独立于 $W_i$ 的标准正态，残差为零时可另取。由选定的次序，最终 $1/2\le u\le1$。如 [1152](../1143-1156/1152-light-dispersion.md)，$|v|\ge |r_i-r_j|/2$。另外
$$
      1-u\le C(d_{ij}^2+R|r_i-r_j|),\qquad
      a(1-u)=o(B_0),\qquad a|v|\le (1+o(1))B_0 .
$$
这来自 $\sigma_i-\sigma_j=(r_j^2-r_i^2)/(\sigma_i+\sigma_j)$。取 $e$ 为 $v$ 的符号，零时任选，以下用 $s=e W_i\in(0,a)$。它的密度在此有固定正下界。将 $N$ 也乘 $e$ 后仍记 $N$。

若 $d_{ij}\ge B_0/8$，在 $a-\min(a,B_0)/2<s<a$ 内，$eW_j$ 的条件均值与 $a$ 相差至多 $C B_0$，标准差在 $[B_0/16,B_0]$。取
$$
              a+2\delta<e W_j<a+\min(B_0,t_i)/2 .
$$
区间长度至少为 $\min(B_0,t_i)/4$ 最终成立，在其中条件密度至少为 $c/B_0$。对 $s$ 再积分即得 (2)。

若 $d_{ij}< B_0/8$，则 $a|v|\ge 3B_0/16$，且因 $v=o(1)$，$B_0=o(a)$。固定 $0\le N\le1$，在 $s=a$ 时 $u s+a|v|+\sigma_j d_{ij}N\ge a+B_0/8$，在 $s=0$ 时小于 $a$。在 $(0,a)$ 内斜率为 $u\le1$，故表达式落在
$$
              (a+2\delta,\ a+\min(B_0,t_i)/16)
$$
的 $s$ 长度至少为 $\min(B_0,t_i)/32$。$N$ 的限制具有固定正概率。因 $\min(a,B_0)=B_0$，仍得 (2)。

## 2　时间积分的增益

回到 [1150 第 2 节](../1143-1156/1150-many-light.md) 的分摊。这里用实际质量时间 $0\le v'\le\beta$，$z(v')=G^{-1}(\alpha-v')$。在行 $i$ 中固定 $Y_i=s,\ |s|<a$，其他各行的条件路径为
$$
 Y_l(v')=r_l z(v')+
       \sigma_l\rho'_{il}\frac{s-r_i z(v')}{\sigma_i}+K_l .
$$
下文的 $s$ 为带符号固定值。在 $v'=0$ 给定 $W_i=s$ 的条件分布正由此式给出。各行对 $z$ 的斜率至多为 $C R$，整段移动量至多 $C R\beta\le\delta$（1158 式 (6)）。记
$$
 M_m(v')=\sum_l t_l\mathbf1_{\{|Y_l(v')|<z(m)\}},\qquad
 \mathcal G=\{v':M_m(v')>m\text{ 对所有 }0\le m\le v'\}.
$$
第一次失效时刻 $T$ 及见证 $m$ 存在，$T\ge m\ge t_i$。对 $T-m\le v'<T$，每个在 $v'$ 满足 $|Y_l(v')|<a$ 的标签，在 $T$ 必满足 $|Y_l(T)|<z(m)$，因为移动量至多 $\delta<t_i\le m\le z(m)-a$。故 $M_0(v')\le m$。

若 (2) 中对 $j$ 的区间条件在路径起点成立，则行 $j$ 始终在 $(-a,a)$ 外，却在 $T$ 有 $|Y_j(T)|<a+t_i\le z(m)$。因此 $M_0(v')\le m-t_j$，该差至少为 $t_i>0$。积分下界从 1 增加到
$$
              \frac{m}{m-t_j}\ge1+\frac{t_j}{\beta}=1+\omega_j .
$$
对所有其他行做通常的积分下界 1，使用 $\delta<\beta\xi$。每行仍去掉整段上某外部项达到 $b$ 的条件路径，代价为 $O(\beta)$ 的条件概率，证明见 1150 第 2 节，只用到 $|s|\le a$ 有界。即使在第 $i$ 行，我们用的下界至多为 $1+\omega_j\le2$，舍去整条路径时只扣掉这一有界下界。

将每行乘以质量 $t_l$、该行的条件密度，再积分。条件密度的下确界在 $|s|<a$ 上积分至少为 $D(1-Cr_l^2-C\beta)$，且逐点至少为起点密度的一半，因为均在紧区间且起点密度有固定正下界。故由 (2)
$$
   \frac{\mathcal P}{D\beta}
    \ge1-C\left(\sum_l\omega_l r_l^2+\beta\right)
        +c_2\omega_i\omega_j\min(1,B_0/a)\min(1,t_i/B_0).             \tag{3}
$$
分摊规则是对实际样本按 $t_l\mathbf1_{\{|Y_l|<a\}}/M_0$ 分，故各行积分之和没有重复计算。$D$ 与 $a$ 同阶，其比值有固定正下界和有限上界。

## 3　矛盾

由 1158 式 (5) 与反证假设，吸收各行 $r_l^2$ 项，(3) 最后一项至多为 $C\beta$。另一方面，
$$
    \frac{B_0}{a}\ge\beta^{1-1/16},\qquad
    \min(1,t_i/B_0)\ge\beta^{o(1)},\qquad
                        \omega_i\omega_j\ge\xi^2=\beta^{o(1)} .
$$
第二式用 $t_i\ge\beta\xi$ 与 1158 式 (6) 的 $B_0$ 上界。因此该项至少为 $\beta^{1-1/16+o(1)}$，与上界矛盾。这就证明了 (1)。本篇不要求中心区间的半宽 $a$ 相对最小外部质量有正下界。
