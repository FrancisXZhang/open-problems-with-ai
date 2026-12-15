**English**　|　[中文](README.zh-CN.md)

# 573–576 · Three tests at every level

[English argument](proof.md) · [Reproduction](../../REPRODUCE.md) · [Output](../results/three-angle-checks.txt)

**Computer-assisted proof draft, pending independent review**

Let $Z\sim N_3(0,R)$ and $p_i=2\Phi(-|Z_i|)$. The draft covers every positive semidefinite correlation matrix $R$, including singular matrices and mixed signs.

$$
\Pr\{p_{(1)}\le\alpha/3\ \text{or}\ p_{(2)}\le2\alpha/3\ \text{or}\ p_{(3)}\le\alpha\}\le\alpha,\qquad 0<\alpha<1.
$$

Equality occurs with three independent p-values, three identical p-values, or a pair of identical p-values independent of the third. The general conjecture for arbitrary numbers of tests remains open here.

| Levels | English |
| --- | --- |
| $0<\alpha\le0.05$ | [Bivariate bounds and conditional regression](../559-566/proof.md) |
| $0.05\le\alpha\le0.90$ | [Integrating the angular derivatives](proof.md) |
| $0.90\le\alpha<1$ | [Overlapping central intervals](../567-572/proof.md) |

From the repository root, with python-flint 0.9.0 and a C++17 compiler, run the six checks together.

~~~sh
cd statistics/gaussian-simes
python3 -B replay.py --three-all
~~~

Replaying the checks verifies the recorded computations. The mathematical reductions and the implementation still need independent scrutiny. No claim of priority is made.
