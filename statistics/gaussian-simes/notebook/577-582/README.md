# 577–582 · Four tests near level one / 四项检验在接近 1 的水平

[English proof](proof.md) · [中文证明](580-four-high.md) · [Reproduction / 复算](../../REPRODUCE.md) · [Output / 记录](../results/four-high-checks.txt)

For four equally weighted two-sided Gaussian tests, this computer-assisted draft covers every correlation matrix, including singular matrices, in the interval below. Here $p_i=2\Phi(-|Z_i|)$ and the parentheses indicate increasing order.\
四项等权双侧高斯检验的计算机辅助证明草稿。允许任意正负相关和奇异相关矩阵，括号表示按升序排列。

$$
 \Pr\{\exists\,k\in\{1,2,3,4\}:\ p_{(k)}\le k\alpha/4\}\le\alpha,\qquad
 0.9999\le\alpha<1.
$$

This includes all four ranks. Equality occurs exactly when distinct groups of identical p-values are independent. The interval is narrow and excludes conventional levels such as 5%. Independent review is pending.\
这里覆盖全部四个排名。等号恰在合并相同的 p 值后各组独立时成立。区间很窄，未覆盖常用的 5% 水平。草稿待独立复核。

**Why three tests matter.** If a test falls in the central interval $p_i>\alpha$, it cannot contribute to rejection. Projecting the other three off that coordinate gives a comparison at the fixed level $3/4$. The main estimate controls the overlap when several tests are central at once.\
**三项结果怎样用到四项上。** 当一项落在中心区间 $p_i>\alpha$ 时，它不能参与拒绝。其余三项经过投影，可与固定在 75% 水平的三项问题比较。主要难点是扣除多项同时落在中心区间产生的重复计数。

| Notes / 笔记 | Argument / 推导 |
| --- | --- |
| [577](577-discrete-merge.md) | Merge nearby directions / 合并邻近方向 |
| [578](578-central-projection.md) · [579](579-fixed-levels.md) | Conditional reduction for any fixed test count / 固定项数的条件性降维 |
| [580](580-four-high.md) | Four tests and the constants / 四项定理及常数 |
| [581](581-residual-gaps.md) · [582](582-close-residuals.md) | Bounds for the residual tests / 残差检验的概率界 |

From the [project directory](../../), run the following with Python 3.10+, python-flint 0.9.0 and a C++17 compiler with thread support.\
在[项目目录](../../)运行。需要 Python 3.10 或更高版本、python-flint 0.9.0 及支持多线程的 C++17 编译器。

~~~sh
python3 -B replay.py --four-high
~~~

The command also replays the [three-test calculation](../573-576/) used at $3/4$. The general conjecture remains open here.\
命令同时复算 $3/4$ 处用到的[三项证明](../573-576/)。一般猜想仍未解决。
