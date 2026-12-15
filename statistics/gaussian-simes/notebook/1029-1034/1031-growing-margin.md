# 1031　当强相关的邻居数增长、水平接近 1 时的定量下界

2026-12-15。解析证明草稿，待独立复核。使用 [297](../297-300/297-compatible-tuples.md) 至 [300](../297-300/300-row-tradeoff.md) 的估计及 [1029](1029-exchange-pair.md)、[1030](1030-uniform-pair.md) 的有限二维比较。一般双侧高斯 Simes 猜想仍未解决。

## 1　命题

考虑等权双侧检验。令 $Z\sim N_m(0,R)$，$R$ 为任意半正定相关阵，$0<\alpha<1$，
$$
 \begin{aligned}
 t&=\alpha/m,\quad T=\log(1/t),\quad \delta=1-\alpha,\quad z_s=\Phi^{-1}(1-s/2),\\
 F&=\Pr\{\exists k:\ p_{(k)}\le kt\},\quad p_i=2\Phi(-|Z_i|),\quad
 r_{ij}=|\rho_{ij}|,\quad V=\sum_{i<j}r_{ij}^2\sqrt{1-r_{ij}^2}.
 \end{aligned}
$$
与 [297 式 (1)](../297-300/297-compatible-tuples.md) 相同，假设存在 $D\ge1$ 满足
$$
 \begin{aligned}
 \mu&=10^{-7}\delta^2/T^2,\qquad
 \max_i\#\{j\ne i:r_{ij}>\mu\}\le D,\qquad M=\max_i\sum_{j\ne i}r_{ij},\\
 K&=10^5 DT/\delta^2\le t^{-1/200},\qquad t M\le K^{-60}.
 \end{aligned} \tag{1}
$$
则沿所有这样的序列，当 $t\to0$ 时一致有
$$
   \boxed{\qquad \alpha-F\ge
          (4\log 2-o(1))\,\frac{t^2 z_{Kt}^2}{\delta}\, V .\qquad} \tag{2}
$$
一致指给定任意正误差，存在共同的 $t$ 上限使其可以替代 $o(1)$。这里的分位数取 $Kt$，保留了增长尺度带来的损失。若 $V=0$，合并相同 p 值后独立，精确取等。

## 2　归约及误差尺度

记 $B_0=t^2 z_{Kt}^2/\delta$。若 (2) 失败，取 $V>0,\ t\to0$ 的违反序列，因而 $\alpha-F\le 4 B_0 V$。沿用 [1023](../1023-1028/1023-row-reduction.md) 的合并、三类位置、$A,N,S,P_C,B_C$。本篇不用其逐行幂和假设。以下说明保留哪些旧估计。

* 由 [298 第 1 节](../297-300/298-moving-scales.md)，最终每个位置的质量为 $w_i t$，其中 $w_i\le 2D\le K$。此处不使用 1023 式 (2) 的常数上限。
* 只需 (1) 即有 [1023 式 (3)、(4)](../1023-1028/1023-row-reduction.md) 及其用到的二项下界，
$$
 \begin{aligned}
 F_*-F&\ge c t K^{-3/2} A,\qquad
 \alpha-F_*\ge(1-o(1))(S+P_C)-O(t^{18}),\\
 S&\ge c t K^{-99/2}N,\qquad P_C\ge cK^{-3/2}B_C .
 \end{aligned} \tag{3}
$$
具体地，298 第 2 节将增益中的 $\delta/K$ 下界取为 $K^{-3/2}$，因为 $\delta\ge K^{-1/2}$。该篇式 (4) 和 [299 式 (1) 至 (3)、第 5 节](../297-300/299-grid-comparison.md) 的误差都是在 (1) 下得到。合并后的定性结论及中间概率不超过 $\alpha$ 的理由仍同 1023 第 2 节。

用 $V\le mM/2$，$z_{Kt}^2\le 2T$，$T\le K$，$mt\le1$，$\delta^{-1}\le\sqrt K$，得
$$
     B_0 V\le C K^{3/2}tM\le C K^{-117/2},\qquad
                tN\le C K^{99/2}(B_0 V+t^{18})=O(K^{-9}). \tag{4}
$$
这里及下文 $t\le K^{-200}$。记 $V_C=\sum_{i<j:\,i,j\in C}w_iw_jr_{ij}^2$。则
$$
             V\le V_C+C K^2(M+1)(A+N),\qquad
           B_0(V-V_C)_+=o(tK^{-3/2} A+S). \tag{5}
$$
证明先用 [1025 第 1 节](../1023-1028/1025-row-budget.md) 的逐组比较。内部至多 $K^2 A$。对不同组 $E_i,E_j$，成员 $l\in E_i,k\in E_j$，平方差至多 $\sqrt2(s_i+s_j)(r_{lk}+r_{ij})$。将 $r_{lk}$ 逐原行求和、$r_{ij}$ 逐代表行求和，合计误差至多 $C K^2 M A$。触及 $J=R\cup G_1$ 的代表平方项至多 $K^2 M N$。第二式用 $t(M+1)\le2K^{-60}$，即使除以较小的 $tK^{-99/2}$，误差系数也至多为 $C K^{3/2+2+99/2-60}=C K^{-7}$。相应量为零时误差也为零。

## 3　外部的全变差误差

固定 $i,j\in C$，$x=w_i t,\ y=w_jt$。实际外部为最终位置中除去二者的所有坐标。星号外部只取 $C\setminus\{i,j\}$ 的位置，保持倍数，改为独立均匀 p 值。对 $Q(x),Q(y),Q(x+y)$，按 [1024 第 1、2 节](../1023-1028/1024-row-exterior.md) 比较两模型。各自超过 $Kt$ 的代价至多 $t^{20}$，由 [297 式 (3)](../297-300/297-compatible-tuples.md)，因为 $x+y\le4Dt$。删掉 $J$ 在网格上的代价至多 $NKt=O(K^{-8})$。对余下坐标的网格插值，1024 式 (2) 的两段分别给出
$$
 C K^4 T^{3/2} t^2 m M,\qquad
 C K^4 T^{3/2} mD t K^{-48}.
$$
第一段 $r\le1/T$ 用行绝对值和。第二段 $r>1/T>\mu$ 每行至多 $D$ 个，且触及 $C$ 的相关至多 $\rho_2$。由 (1) 两式都是 $o(K^{-8})$。所以三个门槛的全变差距离为 $O(K^{-8})$，对所选位置一致。

星号外部总质量 $\beta$ 满足 $0\le\alpha-\beta\le (N+2)Kt=O(K^{-8})$，最大单项质量至多 $Kt$。由 [1029 式 (3)](1029-exchange-pair.md)，其权重总和满足
$$
       0\le\delta^{-1}-L_I
                \le (\alpha-\beta)\delta^{-2}+Kt\delta^{-3}=o(1).
$$
由 [1030 式 (4)](1030-uniform-pair.md) 及 $y\ge t$，对该篇有界量 $Y$ 有
$$
     \mathbb E_* Y\ge4\log2\,(L_I-t^{19}),\qquad
     \mathbb E Y\ge \mathbb E_* Y-O(K^{-7}) .
$$
后一步由 $0\le Y\le6K$。将实际外部代入 [1030 式 (3)](1030-uniform-pair.md)，一致得到
$$
                  P_{ij}\ge (4\log2-o(1)) B_0 w_i w_j r_{ij}^2 . \tag{6}
$$
这个比较没有把实际的 $P_{ij}$ 本身作全变差估计，因此可以保留任意小的 $r_{ij}^2$。

## 4　求和与极小相关

若 $N>0$，(3) 中的加法误差为 $o(S)$。若 $N=0$ 且最终代表间的 $s^2=\sum_{i<j}r_{ij}^2>t^6$，则 $B_C\ge t^2s^2>t^8$，加法误差为 $o(P_C)$。这两种情形用 (3)、(5)、(6) 即得 (2)。

余下 $N=0,\ s\le t^3$。按 [1025 第 3 节](../1023-1028/1025-row-budget.md) 从独立代表展开，余项为 $O(s^3)$，该密度估计只要求拒绝指示有界。每个单对系数在其余代表独立时计算。可直接用 [1030 式 (2)](1030-uniform-pair.md) 的一致下界除以该对相关平方再令相关趋零。此时外部质量为 $\alpha-x-y$，上段的斜率及截断界均适用。因此
$$
           \alpha-F_*\ge(4\log2-o(1)) B_0 V_C-O(s^3).
$$
$V_C\ge s^2,\ s=o(B_0)$，故余项可吸收。$s=0$ 时余项为零。再结合 (3) 的合并增益和 (5)，仍得 (2)，与违反序列矛盾。
