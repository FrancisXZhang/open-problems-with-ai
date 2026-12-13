# Reproduction / 复算

[001 · Paper / 英文稿](../../preprints/001-gaussian-simes/paper.pdf) · [中文证明](notebook/223-halfplus.md) · [Programs / 程序](notebook/checks/) · [Logs / 输出](notebook/results/)

Run from the repository root. The first three checks use only the Python standard library.\
从仓库根目录执行。前三项检查只依赖 Python 标准库。

~~~sh
cd statistics/gaussian-simes
python3 -B replay.py
~~~

| Check / 检查 | Reference output / 记录 |
| --- | --- |
| [Triple exponents / 三项指数](notebook/checks/audit_halfplus_triples.py) | [16,926 + 1,208 boxes](notebook/results/halfplus-triples-checks.txt) |
| [Merging / 合并](notebook/checks/audit_halfplus.py) | [159,049 cells](notebook/results/halfplus-checks.txt) |
| [Allocation / 分摊](notebook/checks/audit_selective_triples.py) | [81,466 cells](notebook/results/selective-triples-checks.txt) |
| [Real algebra / 实代数](notebook/halfplus-lemmas.smt2) | [7 × unsat](notebook/results/halfplus-lemmas-checks.txt) |

## Extended checks / 扩展检查

Continue in the project directory. The reference run used Linux, CPython 3.10.12 and Z3 4.13.4.\
留在项目目录执行。参考环境为 Linux、CPython 3.10.12 和 Z3 4.13.4。

~~~sh
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 -B replay.py --all
~~~

[The runner](replay.py) compares 12 outputs, including eight historical checks. A mismatch produces a diff and a nonzero exit code. The seven algebraic queries cover specific inequalities. The probability arguments still need independent review.\
完整复算比较 12 份记录，其中 8 份是历史检查。若不匹配，程序会显示差异并返回非零退出码。七项代数检查只覆盖指定不等式，概率论证明仍待独立复核。
