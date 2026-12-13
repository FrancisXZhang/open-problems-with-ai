# 357　越线样本在终点的平均得分高于原门槛

2026-12-13。解析草稿，待独立复核。使用 [355](355-smoothing-moments.md) 和 [356](356-smooth-event.md) 的记号与条件，限 $1/a\le h\le T^{1/2000}$。这里不再要求相当一部分样本在早期就越线。这个区别结合了截面增长和终点凸函数的右尾。

## 1　结论与前缀比较

设 $\kappa=1/16000$，故 $h_0=h(1-T^{-2\kappa})$。将 $D$ 取到充分大，仅依赖 $a$ 及第 355 篇已固定的矩阶，则对充分大的 $m$，
$$
 \boxed{\quad \mu\ge T^{-3}\quad\Longrightarrow\quad
 \mathbb E[\mathbf1_E B(L)]\ge h\mu(1+c_a T^{-3\kappa/2}) .\quad}\tag{1}
$$
记 $E_j=\{\max_{l\le j}M(s_l)\ge h_0\}$，$\mu_j=\Pr(E_j)$，$g_j(s)=\mathbb E[\mathbf1_{E_j}B(s)]$。由 356 第 3 节的截面比较，$g_j$ 不减。又有
$$
 g_j(s_j)\ge h_0\mu_j-e_*+
 \sum_{l<j}\big(g_l(s_{l+1})-g_l(s_l)\big).\tag{2}
$$
对 $E_l$ 到 $E_{l+1}$ 新增的样本，$B(s_{l+1})$ 至少为 $h_0$ 减 $M-B$。对已有的样本保留其得分变化。自第 0 档起求和就得 (2)。特别地 $\mu_j\le(1+e_*)/h_0\le1-(1-a)/2$。

## 2　接近饱和的截面不能占据主要贡献

对 $s_j\le s\le s_{j+1}$，写 $x=z(s)$，$W_i=b Z_i+\sigma N_i$，其中 $N_i$ 独立标准正态，独立于原向量。记
$$
 q_i(y)=\Pr(E_j\mid W_i=y),\qquad a_i(s)=\Pr(E_j\mid |W_i|\ge x).
$$
则 $g_j(s)$ 为 $a_i(s)$ 的平均。$1-q_i$ 是偶对数凹函数，见 [334 第 2 节](../331-339/334-slice-gain.md)。令 $\eta=(1-a)/4$，$I=\{i:q_i(x)>1-\eta\}$，$\beta=|I|/m$。本节证明
$$
 \beta\le (h_0-1)\mu_j/4 + O_a(e^{-c T^{1/4}}). \tag{3}
$$

对任意确定的 $I$ 令 $B_I(s)=m^{-1}\sum_{i\in I} B_s(Z_i)$。对每个固定 $\varepsilon>0$，可预先将 $D$ 增大，使
$$
 \|B_I(s)-\beta\|_2\le\varepsilon\beta^{9/10}+O(e^{-c T^{1/4}})
 \qquad(\sqrt T\le s\le L). \tag{4}
$$
对角项由 355 第 4 节的重复标签估计给出。不同下标由 [332 式 (4)](../331-339/332-smoothed-count.md) 对 $b^2r_{ij}$ 的应用，协方差绝对值至多 $C X_{ij}^2 e^{C X_{ij}}$。该上界在全部 $m^2$ 个位置的十阶平均范数可以小于 $\varepsilon^2$，因为 $\sup_{x\ge0}x^{20}e^{-(D-10C)x}\to0$，且 $A_m(D)\le2$。用 Hölder 不等式限制到 $I\times I$，得到方差至多 $\varepsilon^2\beta^{9/5}$ 加对角误差。

对上文选定的 $I$，因 $a_i(s)\ge q_i(x)>1-\eta$ 而 $\mu_j\le1-2\eta$，
$$
 \eta\beta\le\mathbb E[\mathbf1_{E_j}(B_I(s)-\beta)]
 \le \sqrt{\mu_j}\{\varepsilon\beta^{9/10}+O(e^{-cT^{1/4}})\}.
$$
若指数误差已超过左侧一半则 (3) 成立。否则 $\beta\le (2\varepsilon/\eta)^{10}\mu_j^5$。取 $\varepsilon$ 足够小，因 $h_0-1$ 对固定 $a$ 有正下界，得到 (3)。

## 3　若较早期越线已有一定概率

对 $i\notin I$，令 $x'=z(s+1)$，则 $x'/x-1\ge1/(4T)$，由风险率上界 $z+1/z$ 和 $z(s+1)^2\le2(s+1)$ 可得。由 $1-q_i$ 对数凹，
$$
 q_i(x')-q_i(x)
 \ge (1-q_i(x))\left(1-e^{-(q_i(x)-q_i(0))/(4T)}\right)
 \ge \frac{\eta}{8T}(q_i(x)-q_i(0)).
$$
因 $a_i(s)=\int_0^\infty q_i(z(s+v))e^{-v}dv$，有 $a'_i(s)=a_i(s)-q_i(x)$。对 $v\ge1$ 的部分使用上式，将右侧的 $q_i(x)$ 写成 $a_i(s)-a_i'(s)$，用 $q_i(0)\le\mu_j$，得
$$
 a_i'(s)\ge c_a(a_i(s)-\mu_j)/T.
$$
对 $i\in I$ 仍有 $a_i'(s)\ge0$。取平均，用 (2)、(3) 和 $h_0-1\ge c_a h$，得到
$$
 g'_j(s)\ge\frac{c'_a}{T}\,h\mu_j-O_a(e^{-cT^{1/4}}). \tag{5}
$$
导数在各网格区间内使用，$I$ 可以随 $s$ 变化。

设 $j_0$ 为 $s_{j_0}\le L-T^{1-\kappa}$ 的最大下标。若 $\mu_{j_0}\ge\mu T^{-\kappa/2}$，从此处起用 (5)，前面的增量仍非负。代入 (2) 的 $j=n$ 得
$$
 g_n(L)\ge h\mu(1-T^{-2\kappa}+c'_a T^{-3\kappa/2})
            -O_a(e^{-cT^{1/4}}).
$$
这就给出 (1)。

## 4　若绝大多数越线发生在终段

余下设 $\mu_{j_0}<\mu T^{-\kappa/2}$。令 $\xi=T^{-\kappa/2}$，由 355 式 (1) 末行和 Minkowski 积分不等式，
$$
 \left\|\sup_{s_{j_0}\le s\le L}|B(s)-B(L)|\right\|_p
 \le \int_{s_{j_0}}^L\|\partial_s B(s)\|_p\,ds
 \le C_p T^{-\kappa}.
$$
上确界超过 $\xi$ 的概率至多 $C_p T^{-p\kappa/2}=O(T^{-20})$，因为 $p=10^6$。由 356 式 (1)，任一网格点 $M-B>\xi$ 的概率合计也为 $O(T^{-20})$。所以在 $E$ 中除去概率 $\mu\xi+O(T^{-20})$ 的样本后，
$$
 M(L)\ge B(L)\ge h(1-3\xi)=:u.
$$
因 $\mu\ge T^{-3}$，得 $\Pr(M(L)\ge u)\ge\mu/2$。

令 $w=h(1+(\log T)^{-2})$。现在证明 $\Pr(M(L)\ge w)\ge c_a\mu$。对 $M(L)$ 用 356 第 3 节的分位数凹性，写 $f(x)=\Phi^{-1}(\Pr(M(L)\le x))$。由均值至多 $1+e_*$，$f(h_b)\ge-C_a$，其中 $h_b=1+(h-1)/4$。由 $\mu\ge T^{-3}$，$f(u)\le C\sqrt{\log T}$。因为 $u-h_b\ge c_a h$，
$$
 f(w)-f(u)\le\frac{w-u}{u-h_b}\{f(u)-f(h_b)\}
 \le C_a(\log T)^{-3/2}.
$$
从 $f(u)$ 到 $f(w)$ 积分标准正态的单侧风险率，后者至多 $C(1+f(w)_+)$，故两处右尾之比至少 $e^{-C_a/\log T}$。这证明所需下界。

事件 $M(L)\ge w$ 包含于 $E$。计算 $\mathbf1_E M(L)$ 的积分时，先在 $E$ 中 $M(L)\ge u$ 的部分计入 $u$，再在 $M(L)\ge w$ 上补足 $w-u$。于是
$$
 g_n(L)\ge u\{\mu(1-\xi)-O(T^{-20})\}
         +(w-u)c_a\mu-e_* .
$$
因 $(\log T)^{-2}$ 最终大于任意固定常数乘 $\xi$，这比 (1) 所需更强。这样既没有假设一次过线之后就持续过线，也没有假设不同时刻的平滑得分独立。
