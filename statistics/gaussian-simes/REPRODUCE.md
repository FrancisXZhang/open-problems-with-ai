# Reproduction / 复算

[001 · Paper / 英文稿](../../preprints/001-gaussian-simes/paper.pdf) · [中文证明](notebook/228-four-fifths.md) · [Programs / 程序](notebook/checks/) · [Logs / 输出](notebook/results/)

Run from the repository root. The first three checks use only the Python standard library.\
从仓库根目录执行。前三项检查只依赖 Python 标准库。

~~~sh
cd statistics/gaussian-simes
python3 -B replay.py
~~~

| Check / 检查 | Reference output / 记录 |
| --- | --- |
| [Scalar bounds / 标量比较](notebook/checks/audit_four_fifths_bounds.py) | [Exact fractions / 有理数](notebook/results/four-fifths-bounds-checks.txt) |
| [Triple exponents / 三元组指数](notebook/checks/audit_four_fifths_triples.py) | [1,605,209 + 1,159 boxes](notebook/results/four-fifths-triples-checks.txt) |
| [Set inclusions / 集合关系](notebook/checks/audit_four_fifths_sets.py) | [87,561 + 716,504 cells](notebook/results/four-fifths-sets-checks.txt) |
| [Real algebra / 实代数](notebook/four-fifths-lemmas.smt2) | [8 × unsat](notebook/results/four-fifths-lemmas-checks.txt) |

## Extended checks / 扩展检查

Continue in the project directory. The reference run used Linux, CPython 3.10.12 and Z3 4.13.4.\
留在项目目录执行。参考环境为 Linux、CPython 3.10.12 和 Z3 4.13.4。

~~~sh
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 -B replay.py --all
~~~

[The runner](replay.py) compares 17 outputs, including the [weak-correlation supplement](notebook/results/growing-order-checks.txt) and twelve historical checks. A mismatch produces a diff and a nonzero exit code. The eight current algebraic queries cover specific inequalities. The probability arguments still need independent review.\
完整复算比较 17 份记录，包含[弱相关补充检查](notebook/checks/audit_growing_order.py)及 12 份历史检查。若不匹配，程序会显示差异并返回非零退出码。本版八项代数检查只覆盖指定不等式，概率论证明仍待独立复核。
