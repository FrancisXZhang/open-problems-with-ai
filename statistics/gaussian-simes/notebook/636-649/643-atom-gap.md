# 643　单位原子附近不存在第二个最优方向

2026-12-14。解析证明草稿，待独立复核。固定 $A,c>0$，$J$ 如 [634](../630-635/634-active-directions.md)。令 $\mu$ 是 [621](../615-629/621-bridge-compactness.md) 的任意参数测度，$u$ 为单位向量，且
$$
 \mu(\{u,-u\})=w>0 .
$$
则存在 $\sigma_0>0$，对所有 $\|x\|\le1$，
$$
 \boxed{\quad
 0<\sigma=\sqrt{1-\langle u,x\rangle^2}<\sigma_0
 \quad\Longrightarrow\quad J(u)-J(x)\ge e^{-1/\sigma}>0 .
 \quad} \tag{1}
$$
$\sigma_0$ 可依赖整个模型。若 $\mu$ 满足 [634 式 (3)](../630-635/634-active-directions.md)，则 $u,-u$ 附近的一个弱开集不含这两个点以外的任何支撑点。允许原测度在考察前有任意多的方向趋向这两个点。

## 1　先固定有限表

沿用 [642](642-atom-comparison.md) 的记号和常数，取 $a_0=wA/2$。在有限表中另外要求 $|\rho_i|<1$ 对 $i\ge1$ 成立。记 $p_-=G(2)>0,\ p_+=G(1)<1$，$g=2\phi$。置
$$
 L=\theta\gamma g(2)/8,\qquad \ell=L/d.
$$
先固定充分小的 $\epsilon>0$，只依赖 $A,c,a_0$，具体要求见第 2 节。再固定 $0<\eta<p_-/8$ 使 $p_++2\eta<1$。本篇对有限表所需的唯一额外大小限制为
$$
 \sum_{i=1}^n a_i
 \min\left(1,\frac{4\eta}{g(2)(1-|\rho_i|)}\right)
 \le \epsilon/2 . \tag{2}
$$
允许充分小的 $\sigma$ 的上界再依赖 $\eta$。不要求单个 $|\rho_i|$ 有共同的严格小于 1 的上界。

先抽取 $(W,Q_i)$，限制在 [642 式 (5)](642-atom-comparison.md) 的事件内，其概率至少为 $e^{-d/64}$。独立抽 $X$，取其符号与 $W$ 相反、$1\le |X|\le2$。此时 $|rX+\sigma W|=r|X|-\sigma|W|>0$，因为 $\sigma\sqrt d\le\sqrt\sigma$。由 $g$ 在 $[0,2]$ 上的最小值，
$$
 p_-\le p_0\le p_+,\qquad p'-p_0\ge g(2)\sigma |W|\ge 8\ell . \tag{3}
$$

令 $B=\{i\ge1:p_0<p_i\le p_0+\eta\}$。对给定 $W,Q_i$，$i\in B$ 要求
$||\rho_i X+Q_i|-|X||\le\eta/g(2)$。这是因为 $|Z_i|<|X|\le2$。因此 $X$ 落在
$|(\rho_i\pm1)X+Q_i|\le\eta/g(2)$ 中至少一个区间内。在所选长度为 1 的区间上，这部分的 Lebesgue 测度至多为 (2) 中相应的最小值。积分后由 (2)，至少一半长度满足 $a_B=\sum_{i\in B}a_i\le\epsilon$。故给定上述 $(W,Q_i)$ 后，保留 (3) 及 $a_B\le\epsilon$ 的条件概率至少为 $\phi(2)/2$。

## 2　控制其他项，尤其是任意小的 p 值

以下给定刚才保留的全部正态数据。记 $V(I)=\sum_{i\in I}V_i$，$a_I=\sum_{i\in I}a_i$，本节只取 $i\ge1$。由正漂移与零漂移的路径比较及反射式，对任意 $t>0$，
$$
 \Pr(V(I)\le t)\ge 2\bar\Phi(z)\ge\exp[-C_1(z+z^2)],\qquad
 z=a_I/\sqrt t . \tag{4}
$$
空集也成立。最后一式取某个绝对常数 $C_1$ 即可。在 $0\le z\le1$ 用 $-\log(2\bar\Phi)$ 的导数有界，在 $z\ge1$ 用 $2\bar\Phi(z)\ge 2\phi(z+1)$。

要求 $V(B)\le\ell/16$。此处 $z\le4\epsilon\sqrt{d/L}$。选 $\epsilon>0$ 使 $16 C_1\epsilon^2/L<1/128$，则由 (4)，对充分大的 $d$，该要求的条件概率至少为 $e^{-d/64}$。

置 $\zeta=\eta/8$。将 $p_i\le\zeta$ 的项按 $t_j=\zeta 2^{-j}$、$j\ge0$ 分到
$I_j=\{i:t_j/2<p_i\le t_j\}$。这些项与 $B$ 无交集。因为 $|X|\le2$，
$$
 p_i^{-3/5}\le C e^{3 Q_i^2/8}.
$$
事实上 $p_i\ge 2\phi(|Z_i|+1)\ge 2\phi(|Q_i|+3)$，而 $3(|Q_i|+3)^2/10-3 Q_i^2/8$ 有有限上界。由 [642 式 (5)](642-atom-comparison.md) 的矩条件，
$$
 a_{I_j}\le C d^{1/4}t_j^{3/5}.
$$
要求每个 $V(I_j)\le t_j/16$。各组相互独立，由 (4)，这些要求同时满足的条件概率至少为
$$
 \exp\left[-C\sum_{j\ge0}
 \left(d^{1/4}t_j^{1/10}+d^{1/2}t_j^{1/5}\right)\right]
 \ge e^{-d/64}
$$
对充分大的 $d$ 成立。此时若一个集合的最大 p 值落在第 $j$ 段，其质量至多 $\sum_{k\ge j}t_k/16=t_j/8$，故不能成功。

对尚未分组的 $i\ge1$ 要求总质量至多 $\zeta/8$。由 (4)，其概率至少为一个只依赖 $A,\zeta$ 的正常数。这组也独立于前面各组。于是所有 $i\ge1$ 总质量小于 $\zeta$，且单用它们不可能成功。这里用了 $\ell<\zeta$，这在 $\sigma$ 充分小时成立。

## 3　产生一次决定性的变化

取 $\ell/2\le s\le 3\ell/4$，令 $T_-=\sum_{i\ge1:p_i\le p_0}V_i$。给定以上变量，仅对第 0 项要求
$$
 p_0-s-T_-\le V_0\le p_0-s-T_-+\ell/8 . \tag{5}
$$
区间位于 $[p_-/2,p_+]$ 内，因 $a\in[a_0,A]$，密度 $f_a^H$ 在这里有共同正下界。因此条件概率至少为 $C_2\ell$，$C_2>0$。

现在 $L_s(p_0)=1$，用第 0 项、新项和 $T_-$ 所有成员即可。反过来，$T+s\le p_0+\ell/8+\zeta<p_0+\eta$，所以任何成功集都不能使用 $p_i>p_0+\eta$ 的项。删去这些项后，全部剩余质量含新增项至多为 $p_0+\ell/8+\ell/16$，严格小于 $p'$。故 $p'$ 不能使用。再去掉新增项后质量严格小于 $p_0$，第 0 项也不能使用。其余项已由第 2 节排除。因此 $L_s(p')=0$。同时 $1-s-T\ge 1-p_+-\eta>0$，余量密度有正下界。

记 $B_h$ 为 [642 式 (2)](642-atom-comparison.md) 左端将指示事件换为 $\{L_s(p_0)=1,L_s(p')=0\}$ 后的量。若 $h^2\le\ell$，区间内 $f_h^H(s)/h\ge C_3 s^{-3/2}$。由三次 $e^{-d/64}$ 下界和 (5)，
$$
 B_h\ge C_4\sqrt{\ell}\,e^{-3d/64} .
$$
各 $C_j$ 均为正常数。减去 [642 式 (2)](642-atom-comparison.md) 的反向上界后，当 $d$ 足够大时，所剩至少为 $e^{-d/8}\ge e^{-1/\sigma}$。由于 $d\ge c_0\sigma^{-2/3}$，小 $\sigma$ 和 $h^2\le L\sigma$ 足以统一保证上述结论。

## 4　回到参数测度与方向分数

可以把 $x$ 改号使 $r=\langle u,x\rangle>0$，它的双侧分数不变。令 $X=\langle u,Y\rangle$、$rX+\sigma W=Z_x$ 如 [636](636-contact-time.md)。$W$ 为与 $X$ 独立的标准正态，不要求它与其余项独立。

固定 $0<h<A/2$，把原测度的 $\{\pm u\}$ 合并为第 0 项，参数 $a=w(A-h)$。若 $w<1$，从其余测度归一化后独立抽 $y_1,\ldots,y_n$，取参数 $a_i=(1-w)(A-h)/n$，以各自独立的噪声生成 $Z_i$。则 $\rho_i=\langle u,y_i\rangle$，几乎必然 $|\rho_i|<1$。在剩余测度上 (2) 的最小值函数随 $\eta\downarrow0$ 逐点趋于零，又被 1 控制。故可先选 $\eta$ 使其对剩余未归一化测度的积分乘 $A$ 小于 $\epsilon/4$。然后由大数定律，几乎每个方向序列最终都满足 (2)。若 $w=1$ 直接用空余表。

对给定方向，用 [641 式 (3)](641-explicit-score.md) 比较新增 $p'$ 与新增 $p_0$ 的两种接受值。两者之差除以 $h$，恰为第 3 节的正贡献减去反向贡献，后者为 [642 式 (2)](642-atom-comparison.md) 左端。由第 3 节，这个差商最终至少为 $e^{-1/\sigma}$。这里固定 $\sigma$ 和满足 $h^2\le L\sigma$ 的 $h$。可对方向序列取期望再令 $n\to\infty$，因固定 $h$ 时差商有界，且 [641 第 2 节](641-explicit-score.md) 的条件抽样收敛仍适用。最后令 $h\downarrow0$，由 [641 第 3 节](641-explicit-score.md) 的两个导数相减即得 (1)。

若 $J$ 在支撑上等于其最大值，则 $J(u)=J(-u)$ 是最大值，(1) 排除所有 $0<1-\langle u,x\rangle^2<\sigma_0^2$ 的支撑点。特别地，由 [638](638-radial-support.md)，在经过任一单位原子的直线上，全部支撑长度的数目有限。这个证明没有排除支撑中不带质量的单位向量，也不排除不同直线上存在无穷多个原子。
