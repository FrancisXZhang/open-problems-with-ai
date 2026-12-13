# Reproduction / 复算

[001 · Paper / 英文稿](../../preprints/001-gaussian-simes/paper.pdf) · [中文证明](notebook/235-nine-tenths.md) · [Programs / 程序](notebook/checks/) · [Logs / 输出](notebook/results/)

From the repository root, use Python 3 and a C++17 compiler. Set the environment variable `CXX` to the compiler executable if it is not named `c++`. The default run uses Python’s standard library and a temporary directory for the compiled check.\
从仓库根目录执行。基础复算使用 Python 3 标准库与 C++17 编译器。编译器命令默认为 `c++`，也可以用环境变量 `CXX` 指定。临时文件会自动清理。

~~~sh
cd statistics/gaussian-simes
python3 -B replay.py
~~~

| Check / 检查 | Reference output / 记录 |
| --- | --- |
| [Scalar bounds / 标量比较](notebook/checks/audit_nine_tenths_bounds.py) | [Exact intervals / 整数区间](notebook/results/nine-tenths-bounds-checks.txt) |
| [Triple exponents / 三元组指数](notebook/checks/audit_nine_tenths_triples.cpp) | [7,906,848 + 1,556 boxes](notebook/results/nine-tenths-triples-checks.txt) |
| [Direct comparison / 直接枚举](notebook/checks/audit_spoke_direct.py) | [Nine orders / 九种阶数](notebook/results/spoke-direct-checks.txt) |
| [Real algebra with Z3 / 实代数](notebook/nine-tenths-lemmas.smt2) | [9 × unsat](notebook/results/nine-tenths-lemmas-checks.txt) |

## Extended checks / 扩展检查

Continue in the project directory. The reference run used Linux, CPython 3.10.12, GCC 11.4.0 and Z3 4.13.4.\
留在项目目录执行。参考环境为 Linux、CPython 3.10.12、GCC 11.4.0 和 Z3 4.13.4。

~~~sh
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 -B replay.py --supplement
python3 -B replay.py --separated
python3 -B replay.py --all
~~~

The option `--supplement` runs five checks for [Note 238](notebook/238-eleven-twelfths.md). The full run includes them.\
补充稿的五份检查可单独运行，也包含在完整复算中。

| Supplement / 补充检查 | Output / 记录 |
| --- | --- |
| [Scalar bounds / 标量比较](notebook/checks/audit_eleven_twelfths_bounds.py) | [Intervals / 区间](notebook/results/eleven-twelfths-bounds-checks.txt) |
| [Triples / 三元组](notebook/checks/audit_eleven_twelfths_triples.cpp) | [22,776,783 + 1,962 boxes](notebook/results/eleven-twelfths-triples-checks.txt) |
| [Shared neighbors / 共同伙伴](notebook/checks/audit_joint_direct.py) | [Direct computation / 直接复算](notebook/results/joint-direct-checks.txt) |
| [Projections / 投影](notebook/checks/audit_joint_sets.py) | [Finite cases / 有限算例](notebook/results/joint-sets-checks.txt) |
| [Real algebra / 实代数](notebook/tensor-pair.smt2) | [5 × unsat](notebook/results/tensor-pair-checks.txt) |

Use `--separated` for [Note 243](notebook/243-separated.md) and [Note 246](notebook/246-group-range.md). The four outputs are part of the full run.\
第 243 和 246 篇的四份检查可单独运行，也包含在完整复算中。

| Local shares / 局部份额 | Output / 记录 |
| --- | --- |
| [Rational bounds / 有理区间](notebook/checks/audit_local_star_bounds.py) | [Margins / 余量](notebook/results/local-star-bounds-checks.txt) |
| [Real algebra / 实代数](notebook/local-star.smt2) | [10 × unsat](notebook/results/local-star-checks.txt) |
| [Sample decomposition / 样本分解](notebook/checks/audit_local_star_sets.py) | [Finite cases / 有限枚举](notebook/results/local-star-sets-checks.txt) |
| [Group comparisons / 按组比较](notebook/checks/audit_group_shares.py) | [Finite cases and scalar bounds / 枚举与标量界](notebook/results/group-shares-checks.txt) |

[The runner](replay.py) compares 31 outputs, including the [weak-correlation supplement](notebook/results/growing-order-checks.txt) and historical checks. With Z3 on the search path, the option `--z3` adds only the nine current algebraic queries to the default checks. A mismatch produces a diff and a nonzero exit code. The probability arguments still need independent review.\
完整复算比较 31 份记录，包含[弱相关补充检查](notebook/checks/audit_growing_order.py)与历史检查。已安装 Z3 时，可用 `--z3` 选项仅在基础复算上添加本版九项代数检查。输出不匹配时程序会显示差异并返回非零退出码。概率论证明仍待独立复核。
