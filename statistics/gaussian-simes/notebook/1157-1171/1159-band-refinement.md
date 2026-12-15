# 1159　先计未入选的成员，再计它们推高门槛造成的额外损失

2026-12-15。解析证明草稿，待独立复核。沿用 [1157](1157-logarithmic-weights.md) 和 [1158](1158-pair-reserve.md) 的反证序列。本篇处理
$$
                             a\ge\beta^{1/8}.
$$
目标是把过渡区间估计中的 $O(\beta)$ 相对误差改成一个更高次幂及可吸收的相关误差。需要把两个大小都可能达到 $D\beta^2$ 的部分放在一起比较。

## 1　两次计数

按 $X$ 的符号同时翻转。记 $|X|=z(v)=G^{-1}(\alpha-v)$，其中 $0\le v\le\beta$ 对应测度 $dv$。沿这段取同一个标准化残差向量 $V$，
$$
    Y_i(v)=r_i z(v)+\sigma_i V_i,\qquad
    W_i=Y_i(0),\qquad \delta=\beta^{4/3}.
$$
由于 $c-a=O(\beta)$ 与 1158 式 (6)，每项在整段上移动不超过 $\delta$。对各类 $L$，仍取 $U_L=V_{i_L}$，$L(j)$ 表示 $j$ 所属的类。定义
$$
 \begin{aligned}
   I_i&=\mathbf1_{\{|W_i|<a-\delta\}},\qquad Q=\sum_i t_i I_i,\\
   P_j&=\sum_{i:\ L(i)\ne L(j)} t_i I_i,\\
   J_j&=\mathbf1_{\{a\le |W_j|<z(P_j)-\delta\}},\qquad
          T=Q+\sum_j t_j J_j .
 \end{aligned}
$$
若右端区间为空，$J_j=0$。有 $T\le\beta$，因为每个标签至多计入一次。对所有 $0\le v<T$，不存在含 $X$ 的成功集。否则设该集舍去外部质量 $m\le v$，门槛为 $z(m)$。所有 $I_i=1$ 的标签实际绝对值小于 $a$，必须舍去，故 $m\ge Q$。所有 $J_j=1$ 的标签也必须舍去，因为其绝对值小于 $z(P_j)\le z(m)$。于是 $m\ge T$，矛盾。

记 $\mathcal S$ 为外部在整段上至少一次单独成功的残差事件。由此
$$
                   \mathcal P\ge\mathbb E T-\mathbb E[T\mathbf1_{\mathcal S}].
                                                                         \tag{1}
$$
所有事件可测，例如 $\mathcal S$ 为有限个闭合成功条件在紧时间区间上的存在事件。下文的期望只对残差取。

## 2　未入选质量的下界

写 $R_2=\sum_i\omega_i r_i^2$。边际正态密度在有界区域变化可控，且对称区间的概率关于均值为偶函数，故
$$
         \mathbb E Q\ge D\beta(1-C R_2)-C\beta\delta .               \tag{2}
$$
具体地，把标准差 1 换为 $\sigma_i$、均值 0 换为 $r_i a$，在 $[-a,a]$ 上积分的变化至多 $Ca r_i^2$，再缩短区间的误差至多 $C\delta$。

对 $J_j$，先条件于 $W_j=s$。对所有不同类的 $i$，条件观测可沿 $s$ 写成
$$
          W_i(s)=r_i a+\frac{\sigma_i\rho'_{ij}}{\sigma_j}
                              (s-r_j a)+K_i,
$$
$K$ 的分布与 $s$ 无关。因跨类 $\rho'_{ij}\to0$，每个条件标准差趋于 1，斜率绝对值有界。分别对符号 $e=\pm1$，令
$$
             P'_e=\sum_{i:\ L(i)\ne L(j)}
                      t_i\mathbf1_{\{|W_i(ea)|<a-C_0\beta\}},
$$
其中 $C_0$ 固定充分大。若 $a\le e s\le c$，移动至多 $C(c-a)$，故 $P_j(s)\ge P'_e$。对固定 $K$，可取 $a\le e s<z(P'_e)-\delta$，可用长度至少为 $P'_e/g(a)-\delta$，因为 $z'(v)=1/g(z(v))\ge1/g(a)$。

写 $f_j$ 为 $W_j$ 的密度。在此区间 $f_j(s)\ge f_j(ea)-C\beta>0$ 最终成立。按两个符号相加，用
$$
 \begin{aligned}
      f_j(a)+f_j(-a)&\ge g(a)(1-C r_j^2),\\
      \Pr(|W_i(ea)|<a-C_0\beta)
              &\ge D[1-C(r_i^2+(\rho'_{ij})^2)]-C\beta .
 \end{aligned}
$$
第二式因均值绝对值至多 $C(|r_i|+|\rho'_{ij}|)$、条件方差为 $(1-r_i^2)(1-(\rho'_{ij})^2)$，同 (2) 的密度估计。得到
$$
 \mathbb E J_j\ge D\sum_{i:\ L(i)\ne L(j)}
              t_i[1-C(r_i^2+r_j^2+(\rho'_{ij})^2)]-C(\delta+\beta^2).
$$
若用于长度的下界为负，上述下界仍然有效。将跨类残差相关换成类代表相关，误差为 $O(d)$，因为同类标准正态之间的均方距离至多 $2d$。于是
$$
 \sum_j t_j\,\mathbb E J_j
   \ge D\sum_{L\ne M}\beta_L\beta_M
         -C D\beta^2(R_2+P_2+d)-C\beta(\delta+\beta^2).               \tag{3}
$$
这里 $\sum_{L\ne M}$ 按有序对求和。整个推导只用每一个跨类边际的条件方差，不要求所有外部项组成的相关矩阵可逆。

## 3　排除外部单独成功

取 $\epsilon_0=\beta^{1/3}$。除去小于任意固定 $\beta^N$ 的概率外，整段 $|Y_i(v)-U_{L(i)}|\le\epsilon_0$ 同时成立。事实上均值差 $O(R)$，剩余随机差是标准差 $O(d+R^2)$ 的固定正态，由 1158 式 (6) 即得。若 $\mathcal S$ 发生且只用一个类，则有 $|U_L|\ge b_L-\epsilon_0$。若用到至少两类，则有两个不同类代表绝对值至少为 $b-\epsilon_0$。两类相关趋零，带符号和的尾界给后一事件概率至多为 $\beta^{2+o(1)}$。又
$$
 \Pr(b_L-\epsilon_0\le|U_L|<b_L)
       \le \epsilon_0\, g(b_L-\epsilon_0)
       \le C\epsilon_0 b\beta=\beta^{4/3+o(1)}
$$
上式末项表示上界的量级。因而按 $T\le\beta$，
$$
 \mathbb E[T\mathbf1_{\mathcal S}]
      \le\sum_M\mathbb E[T\mathbf1_{\{|U_M|\ge b_M\}}]
                            +O(\beta^{7/3+o(1)}).                    \tag{4}
$$

先看 $Q$。若 $i\in M$，$I_i=1$ 与 $|U_M|\ge b_M$ 的交仅在上述极小例外中可能。若 $i\notin M$，
$$
             \Pr(I_i=1,\ |U_M|\ge b_M)\le\beta_M\Pr(I_i=1)
                                       \le D\beta_M(1+C r_i^2).       \tag{5}
$$
第一式需注意 $W_i$ 平均值可以非零。$I_i=1$ 把 $V_i$ 限在一个包含 0 的区间，因为 $|r_i|a<a-\delta$。给定 $|V_i|$，两个符号等可能，区间内的符号比例随 $|V_i|$ 不增。另一个绝对值超过门槛的条件概率与符号无关，且随 $|V_i|$ 不减。两个反向单调函数的协方差非正，给出 (5)。

再看 $J_j$。同类时仍只有极小例外。不同类时 $J_j$ 要求 $a\le|W_j|\le c$，这段概率为 $O(\beta)$。给定其中任意值，$U_M$ 条件均值有界、方差至多 1，故达到 $b_M$ 的概率至多 $\beta^{1+o(1)}$。因此 (4) 给出
$$
  \mathbb E[T\mathbf1_{\mathcal S}]
     \le D\sum_{L\ne M}\beta_L\beta_M+C D\beta^2 R_2
                    +O(\beta^{7/3+o(1)}).                            \tag{6}
$$

## 4　把两个有序对总和相消

联立 (1) 至 (3) 和 (6)，用 $D\ge c_4\beta^{1/8}$、$d\le\beta^{1+o(1)}$，得
$$
      \frac{\mathcal P}{D\beta}
            \ge1-C R_2-C\beta P_2-C\beta^{1+1/8}.
$$
这里 $4/3-1/8>1+1/8$，故可吸收 $\beta^{7/3+o(1)}$ 的归一化误差。由 1158 式 (5) 和反证假设，$b^2\to\infty$ 使得相应的两项损失吸收 $C R_2+C\beta P_2$。因此
$$
          \xi b B_0\le C\beta^{1+\eta},\qquad
                    \eta=\min(1/8,\eta_0)>0 .                       \tag{7}
$$
由 $\xi=\beta^{o(1)}$，最终 $B_0\le\beta^{1+\eta/2}$。若不计第 2 节的第二次入选限制，(6) 中同阶的有序对总和就没有在这个下界中得到补偿。
