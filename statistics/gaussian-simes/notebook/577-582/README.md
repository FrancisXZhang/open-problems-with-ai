**English**　|　[中文](README.zh-CN.md)

# 577–582 · Four tests near level one

[English proof](proof.md) · [Reproduction](../../REPRODUCE.md) · [Output](../results/four-high-checks.txt)

For four equally weighted two-sided Gaussian tests, this computer-assisted draft covers every correlation matrix, including singular matrices, in the interval below. Here $p_i=2\Phi(-|Z_i|)$ and the parentheses indicate increasing order.

$$
 \Pr\{\exists\,k\in\{1,2,3,4\}:\ p_{(k)}\le k\alpha/4\}\le\alpha,\qquad
 0.9999\le\alpha<1.
$$

This includes all four ranks. Equality occurs exactly when distinct groups of identical p-values are independent. The interval is narrow and excludes conventional levels such as 5%. Independent review is pending.

**Why three tests matter.** If a test falls in the central interval $p_i>\alpha$, it cannot contribute to rejection. Projecting the other three off that coordinate gives a comparison at the fixed level $3/4$. The main estimate controls the overlap when several tests are central at once.

| Notes | Argument |
| --- | --- |
| [577](577-discrete-merge.md) | Merge nearby directions |
| [578](578-central-projection.md) · [579](579-fixed-levels.md) | Conditional reduction for any fixed test count |
| [580](580-four-high.md) | Four tests and the constants |
| [581](581-residual-gaps.md) · [582](582-close-residuals.md) | Bounds for the residual tests |

From the [project directory](../../), run the following with Python 3.10+, python-flint 0.9.0 and a C++17 compiler with thread support.

~~~sh
python3 -B replay.py --four-high
~~~

The command also replays the [three-test calculation](../573-576/) used at $3/4$. The general conjecture remains open here.
