[English](README.md)　|　**中文**

# 形式化核验

[论文](../../../preprints/001-gaussian-simes/low-dimensions/paper.zh-CN.pdf) · [复算](../REPRODUCE.zh-CN.md) · [公理清单](axioms.txt)

**部分形式化。** Lean 核验下表中的命题。论文定理 1 至 3 的完整高斯概率不等式尚未全部形式化。仍需审查解析推导和外部数值证书。

| 文件与命题 | 范围 |
| --- | --- |
| [Simes.lean](Simes.lean) · subset_test, union_good, restore | 任意有限项，过线计数、成功集并与恢复强制项。 |
| [Calibration.lean](Calibration.lean) · share_eq, share_sum, expected_share, calibrated_simes | 满足下述校准等式的有限分布，拒绝概率恰等于名义水平。 |
| Simes.Three.low_bins, high_bins | 三项四档的逐点比较与接受展开。 |
| Simes.Four.forced, short | 四项强制一项后的全部分档和近方向代数界。 |
| Simes.merge, corner_identity, corner_nonneg, valley | 归一化合并与单个切换点的代数计算。 |
| [Cover.lean](Cover.lean) · locate, transfer | 实数水平定位。给定单调性和端点估计，推出合并分支或严格余量。 |
| [Grid.lean](Grid.lean) · valid3, valid4 | 内核检查两组区间表、合并半径和整数余量。 |

## 条件结论

$$
 \Pr(C_i=k,\ p_i\le kt)=kt\Pr(C_i=k)
 \qquad(i=1,\ldots,m,\quad 0\le k\le m).
$$

把第 $i$ 项强制置零时，$C_i$ 是最大成功项数。有限样本空间的总质量为一并且满足上式时，Lean 先证明每项的期望份额为 $t$，再得总拒绝质量 $mt$。独立均匀 p 值按固定门槛分档即可给出这些输入。连续分布到分档的过渡在论文中说明。一般高斯相关下没有假定上述等式成立。

平面证书按 $10^9$ 缩放水平与拒绝概率，角度单位为百万分之一弧度。内核检查 102 行和 59 行的区间覆盖与 $S+L(e+65453)\le La$。分离时的右端点估计 $LF(b)\le S+Le$ 来自正文和外部程序。正态尾计算、角度变分、积分误差及 C++ 枚举尚未在 Lean 内证明。

## 运行

在本目录执行。首次运行需联网获取固定版本的 Lean 和 Mathlib，并为依赖预留数 GB 空间。下面的缓存命令只取这里需要的模块及其依赖。

~~~sh
lake exe cache get Mathlib.Tactic.Linarith Mathlib.Tactic.FieldSimp \
  Mathlib.Tactic.Ring Mathlib.Tactic.NormNum Mathlib.Data.Real.Basic \
  Mathlib.Data.Finset.Card Mathlib.Data.Fintype.Card Mathlib.Data.Fintype.Fin \
  Mathlib.Order.Fin.Basic Mathlib.Algebra.BigOperators.Field \
  Mathlib.Algebra.BigOperators.Group.Finset.Sigma
lake build
~~~

完整核验另需 Python 3.10 以上、python-flint 0.9.0、C++17 编译器和 z3 命令。本次使用 Z3 5.5.0。五条实代数命题的否定均应不可满足。

~~~sh
python3 -B verify.py
~~~

核验程序重新检查四个 Lean 文件、比对 19 个声明的公理依赖，运行五项 Z3 检查，最后重算并逐字节比较 161 行的 Lean 文件。两条具体表格核验定理不依赖任何公理。其他声明至多使用上述三个标准公理。没有使用证明占位、原生求值证明或额外公理。
