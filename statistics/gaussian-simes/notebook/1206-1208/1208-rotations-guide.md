# 1208　两个相近的奇异值 / Two nearly equal singular values

2026-12-15 · 计算机辅助证明草稿，待独立复核。一般猜想在本项目尚未解决。\
Computer-assisted draft awaiting independent review. The general conjecture remains unresolved here.

[旋转公式 / Rotation formula](1206-pair-angles.md) · [区间证书 / Interval certificate](1207-pair-rotation-check.md) · [前两条判据 / Earlier criteria](../1196-1205/1203-four-pairs.md)

## 结论 / Result

设四个联合高斯标准正态变量分成两对。每对内部独立，组间相关矩阵为 $C$，它的奇异值为 $\rho\ge\lambda\ge0$。若
$$
       \boxed{\quad \rho\le0.98,\qquad
            0\le\rho-\lambda\le \rho(1-\rho^2)/1000,\quad}             \tag{1}
$$
则对 $p_i=2\Phi(-|Z_i|)$，所有 $0<\alpha<1$ 都有
$$
 F=\Pr\{\exists k\le4:\ p_{(k)}\le k\alpha/4\}\le\alpha .
$$
等号恰在四项独立时成立。包括 $C=tO$，其中 $O$ 是任意二维正交矩阵，$0\le t\le0.98$。例如
$$
              C=\frac{0.98}{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix}
$$
满足 (1)，补上了 [1203 第 1 节](../1196-1205/1203-four-pairs.md) 中第三个例子。若每对内部绝对相关至多 $10^{-10}$，对 1203 中标准化后的组间矩阵 $T$ 检查 (1) 即可。仍使用原坐标的检验。

Take four jointly Gaussian standard normals in two pairs with independent coordinates within each pair. Write $\rho\ge\lambda$ for the singular values of the cross-correlation matrix $C$. Under (1) the two-sided Simes inequality holds at all levels. Equality requires independence of all four variables and holds then. This includes $C=tO$ for every real orthogonal $2\times2$ matrix $O$ and $0\le t\le0.98$. The displayed example was outside both criteria of [Note 1203](../1196-1205/1203-four-pairs.md). Within-pair absolute correlations up to $10^{-10}$ are also allowed when (1) is checked on the whitened matrix $T$ defined there. The original coordinates still define the tests.

一个限制是，当 $\rho=0.98$ 时，(1) 只允许差距至多 $0.000038808$。例如奇异值 $0.98,0.6$ 不在本篇判据内。\
At $\rho=0.98$ the gap allowed by (1) is only $0.000038808$. For example, singular values $0.98,0.6$ fall outside this criterion.

## 证明 / Proof

$0<\alpha\le0.05$ 与 $0.9999\le\alpha<1$ 分别由 [1060](../1046-1062/1060-four-low.md) 与 [580](../577-582/580-four-high.md) 得出。以下只需处理中段。先假设组内独立。若 $\rho=0$，全表独立。否则保持奇异向量不变，将 $\lambda$ 提到 $\rho$，得到 $C_*=\rho O$。记 $A=1-F$，$J_\alpha=\sqrt{6\alpha(1-\alpha)}$。由 [1206 式 (5)](1206-pair-angles.md) 和 [1207](1207-pair-rotation-check.md) 得
$$
            A(C_*)-A(0)>\rho^2(10^{-6}+J_\alpha/500).
$$
对 [1201 式 (1)](../1196-1205/1201-pairs-modes.md) 的每一项，若 $i+j=2h>0$，则
$$
 0\le \rho^{2h}-\rho^i\lambda^j
   \le 2h\,\rho^{2h}(1-\lambda/\rho)
   \le \frac{2\rho^2}{1-\rho^2}(1-\lambda/\rho)
   \le \rho^2/500 .
$$
这里用 $h\rho^{2h-2}\le1+\rho^2+\cdots+\rho^{2h-2}$ 和 (1)。两个矩阵使用同一组奇异向量，所以级数中的系数一致。由 1201 式 (2) 的绝对和界，
$$
    |A(C_*)-A(C)|\le J_\alpha\rho^2/500,\qquad
                     \alpha-F>10^{-6}\rho^2.
$$
每对内部可以有微小相关时，直接重复 [1203 第 2 节](../1196-1205/1203-four-pairs.md) 的正交化。若 $\rho\le1/25$ 用该节的谱判据，否则 $10^{-6}\rho^2$ 大于恢复原方向的代价。由于 $\rho<1$ 且两组内相关阵正定，整个相关阵正定，不会有完全重合方向。

The endpoint ranges follow from [1060](../1046-1062/1060-four-low.md) and [580](../577-582/580-four-high.md). For the middle range, [1206](1206-pair-angles.md) decomposes the equal-singular-value model into cosine modes. The certified lower bound in [1207](1207-pair-rotation-check.md) holds at every angle. Replacing the smaller singular value by the larger one leaves the singular vectors fixed. The termwise bound above and the absolute coefficient sum in [1201](../1196-1205/1201-pairs-modes.md) control the change in acceptance probability. The remaining margin handles small within-pair correlations by [1203](../1196-1205/1203-four-pairs.md).

## 复算 / Reproduction

在 statistics/gaussian-simes 目录运行。需支持 fork 的系统、Python 3.10 或以上、python-flint 0.9.0 与支持有符号 128 位整数的 GNU C++17 编译器。默认使用至多六个进程，可设置 SIME_WORKERS 调整。\
Run from statistics/gaussian-simes on a system supporting fork, with Python 3.10 or later, python-flint 0.9.0 and a GNU C++17 compiler supporting signed 128-bit integers. The main check uses up to six workers by default. Set SIME_WORKERS to adjust this.

~~~sh
python3 -B replay.py --pair-rotations
~~~

[1207 第 4 节](1207-pair-rotation-check.md) 列出 920 个按边次数直接计算的系数比较等交叉核对。另用未定义行为检测选项重新编译 C++，重跑 982 个终止区间，输出相同。尚未形式化。\
[Section 4 of 1207](1207-pair-rotation-check.md) describes the finite checks, including 920 comparisons against coefficients computed by counting edge multiplicities. A separate run with undefined behavior sanitization reproduced the output for all 982 terminal intervals. There is no formal verification.
