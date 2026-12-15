# Formal verification / 形式化核验

[Paper / 论文](../../../preprints/001-gaussian-simes/low-dimensions/paper.pdf) · [Reproduction / 复算](../REPRODUCE.md) · [Axiom report / 公理清单](axioms.txt)

**Partial verification.** Lean 4.24.0 checks the following parts of the article. The Gaussian probability bounds in Theorems 1–3 still require mathematical review and the external numerical certificates. None of the three full theorems is asserted as a Lean theorem.

**部分形式化。** Lean 核验下表中的命题。论文定理 1 至 3 的完整高斯概率不等式尚未全部形式化。仍需审查解析推导和外部数值证书。

| Source and declarations / 文件与命题 | Scope / 范围 |
| --- | --- |
| [Simes.lean](Simes.lean) · subset_test, union_good, restore | Any finite number of tests. Rank counts and successful sets are equivalent. Unions succeed. Restoring a forced coordinate determines its membership and the maximal set. / 任意有限项，过线计数、成功集并与恢复强制项。 |
| [Calibration.lean](Calibration.lean) · share_eq, share_sum, expected_share, calibrated_simes | Exact equality for finite laws satisfying the calibration identity below. / 满足下述校准等式的有限分布，拒绝概率恰等于名义水平。 |
| Simes.Three.low_bins, high_bins | All 64 triples. Positive remainder, pair bound, merge loss, both price tables in N561, and the pointwise acceptance expansion in N567. / 三项四档的逐点比较与接受展开。 |
| Simes.Four.forced, short | All 125 label triples after forcing one of four tests, including the strip implication of N1046. Short-edge algebra in N1060. / 四项强制一项后的全部分档和近方向代数界。 |
| Simes.merge, corner_identity, corner_nonneg, valley | Weighted comparison after normalization, moving-boundary algebra and bounds for one switch, §§7–9. / 归一化合并与单个切换点的代数计算。 |
| [Cover.lean](Cover.lean) · locate, transfer | Locate a covering row for an arbitrary real level. Given monotonicity and separated-case endpoint estimates, return an applicable merge band or a strict margin. / 实数水平定位。给定单调性和端点估计，推出合并分支或严格余量。 |
| [Grid.lean](Grid.lean) · valid3, valid4 | Kernel reduction of the two finite lists, including the allowed merge radii, adjacent intervals and integer inequalities. / 内核检查两组区间表、合并半径和整数余量。 |

## What is conditional / 条件结论

Let $t=\alpha/m$ and $C_i$ be the largest successful count when the $i$th p-value is set to zero. For a finite law with total mass one, the Lean calibration theorem assumes $t\ge0$ and

$$
 \Pr(C_i=k,\ p_i\le kt)=kt\Pr(C_i=k)
 \qquad(i=1,\ldots,m,\quad 0\le k\le m).
$$

It proves the exact rejection mass $mt$ by first proving expected share $t$ for each index. For independent uniform p-values and $mt\le1$ this input follows because the forced count depends only on the other coordinates. Binning at the fixed thresholds preserves the needed events. The passage from continuous independence to the finite inputs is explained in the paper. This input is **not** assumed for arbitrary Gaussian correlation.

把第 $i$ 项强制置零时，$C_i$ 是最大成功项数。有限样本空间的总质量为一并且满足上式时，Lean 先证明每项的期望份额为 $t$，再得总拒绝质量 $mt$。独立均匀 p 值按固定门槛分档即可给出这些输入。连续分布到分档的过渡在论文中说明。一般高斯相关下没有假定上述等式成立。

For the planar transfer both the level and $F$ are scaled by $10^9$. The separation is in millionths of a radian. A row contains $(a,b,\beta,L,S,e)$ where $S$ is the largest sum of rounded grid values and $e$ is an upper integer for the scaled error. The kernel checks $S+L(e+65453)\le La$. The transfer takes $LF(b)\le S+Le$ as input when the minimum separation reaches the row's radius. It does not rederive that estimate.

平面证书按 $10^9$ 缩放水平与拒绝概率，角度单位为百万分之一弧度。内核检查 102 行和 59 行的区间覆盖与 $S+L(e+65453)\le La$。分离时的右端点估计 $LF(b)\le S+Le$ 来自正文和外部程序。正态尾计算、角度变分、积分误差及 C++ 枚举尚未在 Lean 内证明。

## Replay / 运行

Use Lean through elan or a matching Lean and Lake installation. Run in this directory. The toolchain and all dependency revisions are pinned. A first run needs network access and several GB for Mathlib. The targeted cache command downloads only modules needed here and their dependencies.

在本目录执行。首次运行需联网获取固定版本的 Lean 和 Mathlib，并为依赖预留数 GB 空间。下面的缓存命令只取这里需要的模块及其依赖。

~~~sh
lake exe cache get Mathlib.Tactic.Linarith Mathlib.Tactic.FieldSimp \
  Mathlib.Tactic.Ring Mathlib.Tactic.NormNum Mathlib.Data.Real.Basic \
  Mathlib.Data.Finset.Card Mathlib.Data.Fintype.Card Mathlib.Data.Fintype.Fin \
  Mathlib.Order.Fin.Basic Mathlib.Algebra.BigOperators.Field \
  Mathlib.Algebra.BigOperators.Group.Finset.Sigma
lake build
~~~

For the complete audit below, also install Python 3.10+, python-flint 0.9.0, a C++17 compiler and the z3 executable. Tested with Z3 5.5.0. The [five polynomial queries](algebra.smt2) are supplementary solver checks. Each negated implication should give unsat.

完整核验另需 Python 3.10 以上、python-flint 0.9.0、C++17 编译器和 z3 命令。本次使用 Z3 5.5.0。五条实代数命题的否定均应不可满足。

~~~sh
python3 -B verify.py
~~~

The [audit](verify.py) elaborates the four source files again, compares the dependencies of 19 declarations with the recorded list, runs the five queries, then [recomputes](emit_grid.py) the 161 rows and compares the Lean source byte for byte. Only the usual Lean axioms propext, Classical.choice and Quot.sound appear, with smaller sets for some declarations. Both concrete coverage statements are axiom-free. No proof holes, native evaluation tactics or additional axioms are used.

核验程序重新检查四个 Lean 文件、比对 19 个声明的公理依赖，运行五项 Z3 检查，最后重算并逐字节比较 161 行的 Lean 文件。两条具体表格核验定理不依赖任何公理。其他声明至多使用上述三个标准公理。没有使用证明占位、原生求值证明或额外公理。
