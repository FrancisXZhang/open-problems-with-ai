[English](README.md)　|　**中文**

# 577–582 · 四项检验在接近 1 的水平

[中文证明](580-four-high.md) · [复算](../../REPRODUCE.zh-CN.md) · [记录](../results/four-high-checks.txt)

四项等权双侧高斯检验的计算机辅助证明草稿。允许任意正负相关和奇异相关矩阵，括号表示按升序排列。

$$
 \Pr\{\exists\,k\in\{1,2,3,4\}:\ p_{(k)}\le k\alpha/4\}\le\alpha,\qquad
 0.9999\le\alpha<1.
$$

这里覆盖全部四个排名。等号恰在合并相同的 p 值后各组独立时成立。区间很窄，未覆盖常用的 5% 水平。草稿待独立复核。

**三项结果怎样用到四项上。** 当一项落在中心区间 $p_i>\alpha$ 时，它不能参与拒绝。其余三项经过投影，可与固定在 75% 水平的三项问题比较。主要难点是扣除多项同时落在中心区间产生的重复计数。

| 笔记 | 推导 |
| --- | --- |
| [577](577-discrete-merge.md) | 合并邻近方向 |
| [578](578-central-projection.md) · [579](579-fixed-levels.md) | 固定项数的条件性降维 |
| [580](580-four-high.md) | 四项定理及常数 |
| [581](581-residual-gaps.md) · [582](582-close-residuals.md) | 残差检验的概率界 |

在[项目目录](../../README.zh-CN.md)运行。需要 Python 3.10 或更高版本、python-flint 0.9.0 及支持多线程的 C++17 编译器。

~~~sh
python3 -B replay.py --four-high
~~~

命令同时复算 $3/4$ 处用到的[三项证明](../573-576/README.zh-CN.md)。一般猜想仍未解决。
