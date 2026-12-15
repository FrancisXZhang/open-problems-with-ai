# 742　原有限问题在全部显著性水平上的近似等号

2026-12-15。解析证明草稿待独立复核。采用 [740](740-finite-transfer.md) 的单位方向 $x_i$、正权重 $w_i$ 和 $d$ 维标准高斯 $Y$。表长 $n$ 不限，$w_i$ 合计 1。$E_x(\alpha)$ 表示加权双侧 Simes 拒绝事件，$F_x(\alpha)=\Pr(E_x(\alpha))$。取 $w_i=1/n$ 即原等权问题。

## 1　结论

令
$$
 r_{ij}=|\langle x_i,x_j\rangle|,\qquad
 e=\sum_{i,j} w_iw_j r_{ij}^2\sqrt{1-r_{ij}^2}.
$$
存在一组正交单位基和一张表 $y_i$，各 $y_i$ 都是基中的一个向量，使用同一组原权重和同一高斯样本。这个选择与显著性水平无关。对每个 $0<\alpha<1$，
$$
 \boxed{\quad
 |F_x(\alpha)-\alpha|\le
 \Pr(E_x(\alpha)\mathbin{\triangle}E_y(\alpha))
 \le C d^2 \sqrt\alpha\, e^{1/4} .
 \quad} \tag{1}
$$
$C$ 是绝对常数，$d$ 可取原相关矩阵的秩。不要求任何独立背景、最小权重、角度间隔或非奇异性。在固定秩下，只要 $e\to0$，拒绝率就在全部水平上一致趋于等号。右侧没有固定符号的信息，且在 $d$ 大时可能远大于 1。

先允许任意指定的正交轴表 $y_i$，令
$$
 b=\sum_i w_i s_i,\qquad s_i=\sqrt{1-\langle x_i,y_i\rangle^2}.
$$
将证明
$$
 \Pr(E_x(\alpha)\mathbin{\triangle}E_y(\alpha))
 \le C d^{7/4}\sqrt{\alpha b}. \tag{2}
$$
对 [741](741-radial-transfer.md) 中两个方向的差事件，只要先成功的那张表的临界集满足 $\alpha q\le1/2$，已有 (2) 所需的界。余下情形满足 $\alpha>1/2$，且在实际观测样本上，拒绝的表有质量至少 $1/2$ 的成功集。

## 2　只需检查大子集的临界值

令 $\epsilon=\sqrt b$。若 $\epsilon=0$，两表完全相同至多差符号。对本节剩余的高水平情形，若 $\epsilon\ge1/8$ 则放大绝对常数即可。设 $0<\epsilon<1/8$。删去 $s_i>\epsilon$ 的项，共损失至多 $\epsilon$ 的权重。若 $R=\|Y\|$，保留项两表的 p 值逐项相差至多 $2R\epsilon$，由 $G$ 的 Lipschitz 界和方向调号后距离至多 $\sqrt2 s_i$ 得出。

正交表每条坐标轴上的总权重为 $b_j$，允许有些为零。轴上的 p 值记为 $U_j$，它们是独立均匀变量。定义
$$
 S=\min_{J\subset\{1,\ldots,d\}:\,b(J)\ge1/4}
      \frac{\max_{j\in J} U_j}{b(J)},\qquad b(J)=\sum_{j\in J}b_j .
$$
在上述尚未覆盖的差异事件上必有
$$
 |S-\alpha|\le 8\epsilon(1+R). \tag{3}
$$

* 若原表有质量 $q\ge1/2$ 的成功集，正交表未拒绝。删去移动大的项后，取其余成员对应各轴的并，质量 $b(J)\ge q-\epsilon\ge1/4$，其 p 值都至多为 $\alpha q+2R\epsilon$。故 $S\le\alpha+(\alpha+2R)\epsilon/b(J)$。正交表未拒绝保证 $S>\alpha$。
* 若正交表有质量至少 $1/2$ 的成功集，原表未拒绝。合并同轴成员得到 $S\le\alpha$。取实现 $S$ 的任一组轴 $J$，把属于它们的所有原项中移动大的删去，保留质量至少 $b(J)-\epsilon>0$。若 $S b(J)+2R\epsilon\le\alpha(b(J)-\epsilon)$，原表就会拒绝。故 $\alpha-S<(\alpha+2R)\epsilon/b(J)$。

这两条比较都只要求**存在**一个足够重的成功集。第二条允许实现 $S$ 的轴集与最初的成功集不同。

## 3　负对数的最小值

有绝对常数 $C$，对 $\alpha>1/2$，
$$
 \Pr\{|S-\alpha|\le8\epsilon(1+R)\}\le C d^{3/2}\epsilon . \tag{4}
$$
若 $S<1/4$，(3) 要求 $8\epsilon(1+R)>1/4$，用 Markov 不等式和 $\mathbb E R\le\sqrt d$ 即可。

令 $T_j=-\log U_j$，$W=\min_j T_j$，$D_j=T_j-W$。$T_j$ 独立服从单位速率的指数分布，$W$ 服从速率 $d$ 的指数分布，且与整个向量 $D$ 独立。事实上在最小下标固定的区域作变量变换，密度为 $\exp(-dW-\sum_jD_j)$，雅可比绝对值为 1，各个区域使用相同的 $W$ 因子。于是
$$
 S=e^{-W}S_*(D),\qquad S_*(D)\le1,\qquad
 R^2\le 2\sum_jT_j=2dW+2\sum_jD_j .
$$
第一式来自齐次性，第二式使用全部坐标轴。最后一式是 $G(x)\le e^{-x^2/2}$ 逐坐标求和。虽有权重为零的坐标轴，它们仍给出这个欧氏长度的控制。

若 $S\ge1/4$，则 $W\le\log4$。给定 $D$，(3) 要求
$$
 |e^{-W}S_*(D)-\alpha|
 \le 8\epsilon\left(1+\sqrt{2d\log4+2\sum_jD_j}\right).
$$
在所考察的范围，左侧绝对值里面的函数关于 $W$ 递减且导数绝对值至少为 $1/4$。可行 $W$ 的区间长度至多为右边的 8 倍。条件密度不超过 $d$，再用 $\mathbb E\sum D_j\le d$ 和 Jensen 不等式得 (4)。这里并未把 $S$ 和 $R$ 当作相互独立。

## 4　合并

由 (4) 和 [741 式 (1)](741-radial-transfer.md) 的两个方向得到 (2)，因为 (4) 只在 $\alpha>1/2$ 时使用。用 [735 式 (1)](../726-736/735-orthogonal-groups.md) 选正交基并取每条原方向最近的轴，有 $b\le9\sqrt{d e}$。代入 (2) 即得 (1) 的第二个界。第一个界因为正交轴上的检验合并后由 [39](../001-050/39-independent.md) 有 $F_y(\alpha)=\alpha$。

(1) 是对每个显著性水平都成立的同一上界，不能把不同水平上发生判定差异的事件取并后仍用相同右侧。它也未证明 $F_x(\alpha)-\alpha$ 对任意单一水平一定非正。
