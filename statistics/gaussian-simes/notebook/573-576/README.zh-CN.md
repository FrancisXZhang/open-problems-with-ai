[English](README.md)　|　**中文**

# 573–576 · 三项检验的全部显著性水平

[中文证明](573-three-levels.md) · [复算](../../REPRODUCE.zh-CN.md) · [结果](../results/three-angle-checks.txt)

**计算机辅助证明草稿，待独立复核**

对三个等权双侧高斯检验，草稿允许任意半正定相关矩阵，包括奇异矩阵和正负混合相关。

$$
\Pr\{p_{(1)}\le\alpha/3\ \lor\ p_{(2)}\le2\alpha/3\ \lor\ p_{(3)}\le\alpha\}\le\alpha,\qquad 0<\alpha<1.
$$

等号恰好有三类。三项独立，三项 p 值完全相同，或两项 p 值完全相同且与第三项独立。任意项数的一般猜想仍未解决。

| 水平 | 中文 |
| --- | --- |
| $0<\alpha\le0.05$ | [二元比较与条件回归](../559-566/561-three-low.md) |
| $0.05\le\alpha\le0.90$ | [合并](573-three-levels.md) · [导数](574-angle-gradient.md) · [覆盖](575-angle-cover.md) · [核验](576-angle-audit.md) |
| $0.90\le\alpha<1$ | [中心区间重叠](../567-572/567-three-overlap.md) |

在仓库根目录运行以下命令，需 python-flint 0.9.0 和支持 C++17 的编译器。

~~~sh
cd statistics/gaussian-simes
python3 -B replay.py --three-all
~~~

复算核验记录中的计算。数学化简和程序实现仍需独立审查。本项目不主张学术优先权。
