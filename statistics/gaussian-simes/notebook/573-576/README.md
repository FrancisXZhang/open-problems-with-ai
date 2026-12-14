# 573–576 · Three tests at every level / 三项检验的全部显著性水平

[English argument](proof.md) · [中文证明](573-three-levels.md) · [Reproduction / 复算](../../REPRODUCE.md) · [Output / 结果](../results/three-angle-checks.txt)

**Computer-assisted proof draft, pending independent review / 计算机辅助证明草稿，待独立复核**

Let $Z\sim N_3(0,R)$ and $p_i=2\Phi(-|Z_i|)$. The draft covers every positive semidefinite correlation matrix $R$, including singular matrices and mixed signs.\
对三个等权双侧高斯检验，草稿允许任意半正定相关矩阵，包括奇异矩阵和正负混合相关。

$$
\Pr\{p_{(1)}\le\alpha/3\ \text{or}\ p_{(2)}\le2\alpha/3\ \text{or}\ p_{(3)}\le\alpha\}\le\alpha,\qquad 0<\alpha<1.
$$

Equality occurs with three independent p-values, three identical p-values, or a pair of identical p-values independent of the third. The general conjecture for arbitrary numbers of tests remains open here.\
等号恰好有三类。三项独立，三项 p 值完全相同，或两项 p 值完全相同且与第三项独立。任意项数的一般猜想仍未解决。

| Levels / 水平 | English | 中文 |
| --- | --- | --- |
| $0<\alpha\le0.05$ | [Bivariate bounds and conditional regression](../559-566/proof.md) | [二元比较与条件回归](../559-566/561-three-low.md) |
| $0.05\le\alpha\le0.90$ | [Integrating the angular derivatives](proof.md) | [合并](573-three-levels.md) · [导数](574-angle-gradient.md) · [覆盖](575-angle-cover.md) · [核验](576-angle-audit.md) |
| $0.90\le\alpha<1$ | [Overlapping central intervals](../567-572/proof.md) | [中心区间重叠](../567-572/567-three-overlap.md) |

From the repository root, with python-flint 0.9.0 and a C++17 compiler, run the six checks together.\
在仓库根目录运行以下命令，需 python-flint 0.9.0 和支持 C++17 的编译器。

~~~sh
cd statistics/gaussian-simes
python3 -B replay.py --three-all
~~~

Replaying the checks verifies the recorded computations. The mathematical reductions and the implementation still need independent scrutiny. No claim of priority is made.\
复算核验记录中的计算。数学化简和程序实现仍需独立审查。本项目不主张学术优先权。
