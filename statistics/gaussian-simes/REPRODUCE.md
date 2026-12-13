# 复算说明 / Reproduction guide

[项目报告 / Report](README.md) · [发起人的提示词 / Initiator’s prompts](PROMPTS.md) · [第 223 篇 / Note 223](notebook/223-halfplus.md)

## 快速检查 / Quick check

从仓库根目录执行。此路径仅使用 Python 标准库，无需联网。  
Run from the repository root. These checks use only the Python standard library and work offline.

~~~sh
cd statistics/gaussian-simes
python3 -B replay.py
~~~

程序会重新执行三份确定性检查，并把每份标准输出与仓库中的记录逐行比较。若有差异，程序会输出差异并以非零状态结束。  
Three deterministic programs run locally. The script compares their outputs against the stored logs, prints a diff on a mismatch, and exits with a nonzero status.

| 检查 / Check | 对照记录 / Reference output | 适用范围 / Coverage |
| --- | --- | --- |
| [三项指数 / Triple exponents](notebook/audit_halfplus_triples.py) | [16,926 + 1,208 boxes](notebook/halfplus-triples-checks.txt) | 覆盖完整的指定参数盒，见 [219 §4](notebook/219-three-weights.md) 和 [223 §2](notebook/223-halfplus.md)。<br>Integer enclosures for the stated parameter domain. |
| [合并与常数 / Merging and constants](notebook/audit_halfplus.py) | [159,049 cells](notebook/halfplus-checks.txt) | 有理数常数和五项格子实例。<br>Rational constants and finite five-coordinate examples. |
| [分摊 / Triple allocation](notebook/audit_selective_triples.py) | [81,466 cells](notebook/selective-triples-checks.txt) | 检查给定格子内所有三元组分类。较早的常数属于第 220 篇。<br>All assignments of weak triples on the listed cells. The earlier constants apply to Note 220. |

## 扩展检查 / Extended checks

环境为 Linux 和 CPython 3.10.12。以下从本项目目录运行。Python 环境需要支持 venv 和 pip。  
The reference run used Linux and CPython 3.10.12. Run the following in the project directory with venv and pip available.

~~~sh
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 -B replay.py --z3
python3 -B replay.py --all
~~~

带有 --z3 的命令在快速检查之外运行 [SMT-LIB 文件](notebook/halfplus-lemmas.smt2)。Z3 4.13.4 应对七个实代数反例条件分别输出 [unsat](notebook/halfplus-lemmas-checks.txt)。--all 再运行八份历史检查，共比较十二份记录。程序清单见 [replay.py](replay.py)。  
The Z3 option adds seven real-algebraic queries to the quick check. Each asks whether an auxiliary inequality can fail under the specified constraints. The expected answer is unsat in each case. The full option adds eight historical checks for twelve output comparisons in total.

[guard.py](notebook/guard.py) 是可选的 Linux 磁盘空间监控脚本。使用它运行命令时，如果可用空间降至 30 GB 或以下，脚本会停止计算并返回 75。  
An optional Linux disk guard stops its child process at 30 GB of free space or below, with exit code 75.

~~~sh
python3 notebook/guard.py -- python3 -B replay.py --all
~~~

## 结果怎样解读 / Interpreting results

计算一致说明本次运行复现了指定文件中的输出。它没有核实高斯条件概率、积分变换、所有极限的一致性或任意维的完整定理。[第 223 篇第 4 节](notebook/223-halfplus.md) 列出优先复核的部分。历史浮点输出可能因平台和依赖版本而有末位差异。重跑时请记录 Git 提交号、依赖版本、命令及原始输出。

A match reproduces the selected computations. Conditional Gaussian arguments, changes of variables, uniform limiting estimates and the general conjecture still require mathematical review. See Section 4 of Note 223 for the main audit targets. Historical floating-point output may vary in the last digits across platforms. Record the commit, versions, commands and outputs used in any new run.
