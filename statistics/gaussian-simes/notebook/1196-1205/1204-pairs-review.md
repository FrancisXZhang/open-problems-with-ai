# 1204　两对检验的证明与程序各核查了什么

2026-12-15。计算机辅助证明草稿，待独立复核。以下核查由本项目完成，未形式化，未核定文献优先权。一般猜想仍未在本项目得到解决。

## 1　复算

在统计项目的 statistics/gaussian-simes 目录，使用 Python 3.10 或以上、python-flint 0.9.0 与支持有符号 128 位整数的 GNU C++17 编译器，运行

~~~sh
python3 -B replay.py --rank-one-pairs
~~~

命令名沿用最初处理的秩一情形，亦包含后续的两个奇异值判据。C++ 程序自动在临时目录编译。两项较长的检查默认分别至多使用六个工作进程，可用环境变量 SIME_WORKERS 调整。每次运行按确定顺序汇总，完整复算需要几分钟或更长时间。

| 核查范围 | 计算 | 记录 |
| --- | --- | --- |
| [1197](1197-pairs-inner.md) 秩一且平方和至多 0.98 | [制表](../checks/check_rank_one_pairs.py) · [直接递推](../checks/rank_one_pairs.cpp) | [1,149 段](../results/rank-one-pairs-checks.txt) |
| [1200](1200-pairs-certificate.md) 秩一延伸到奇异边界，单个相关平方至多 0.985 | [控制](../checks/check_pair_extension.py) · [递推](../checks/pair_elevation.cpp) · [积分上界](../checks/check_pair_cost.py) | [3,207 段](../results/pair-extension-checks.txt) |
| [1200 第 4 节](1200-pairs-certificate.md) 合并后一个独立方向占两份 | [双份权重](../checks/check_pair_merge.py) | [116 段](../results/pair-merge-checks.txt) |
| [1202](1202-pairs-spectrum.md) 组间算子范数至多 0.9 | [矩阵范数界](../checks/check_pair_spectrum.py) | [1,501 段](../results/pair-spectrum-checks.txt) |
| [1203](1203-four-pairs.md) 涉及的有限核对 | [交叉检查](../checks/audit_pair_extension.py) | [记录](../results/pair-extension-audit.txt) |

简版 1197 不参与 1203 的证明。后四项和前一组星形核验共用部分程序，特别是 [Hermite 积分](../checks/check_star_bernstein.py)、[尾部向量上界](../checks/check_star_bridge.py)、[近重合合并](../checks/check_star_merge.py) 与[离散核查](../checks/audit_star_bridge.py)。近重合比较本身的角度证书依赖 [1191 第 1 节](../1188-1195/1191-star-merging.md)。另可分别运行以下命令复算相关的早期记录。

~~~sh
python3 -B replay.py --star-series
python3 -B replay.py --four-low
python3 -B replay.py --four-high
python3 -B replay.py --three-all
~~~

## 2　独立计算到哪一步

* 由排名条件检查 400 个混合差分和三个对角区域互不相交的性质，重建 625 个四项指示及 125 个重复第一项的指示。再枚举两对有序档号的接受搭配，得到六个非空行类别。核对四阶张量的 256 个系数。
* 将生成函数的四条边分别展开，枚举具有指定偶数次数的边重数。在 $h=1,\ldots,15$ 的 1,495 种次数配置中，有理数计算与 [1196 式 (1)](1196-rank-one-block.md) 的阶乘化简一致。
* 在 108 组有理数参数上，直接用分块协方差、回归和二阶矩阵求逆，核对 [1198](1198-pairs-variation.md) 的 $M$、外部条件方差及 [1199](1199-pairs-cost.md) 的同号条件抵消恒等式。确认 [1203](1203-four-pairs.md) 用到的合并角度、谱与扰动常数。
* 分别对两个 C++ 递推器，在四个特定水平区间上比较 8、13、20 阶的结果。Python 保留每个有序次数对，显式计算四个父项。24 次计算的末阶共有 5,744 个有序位置。逐次比较前缀最小值及末层最小值，这里尾部字段设为零，只检查有限递推。主证书另用非零尾部界。
* 在另选四段水平上，对 [1202](1202-pairs-spectrum.md) 的 2 至 48 层以有理数显式遍历所有有序下标，合计 161,680 个，按原始中央二项式因子和删减条件重算下界，与按对称性压缩的结果一致。这一步复用了向量制表及区间内积。

以上抽查不能替代连续参数的证明。两套 C++ 程序使用不同配对和截断，不能直接把它们的末层数值等同。有限区间覆盖的有效性还依赖于各篇解析误差界、区间库、编译器与整数算术。尤其需要复查 1199 中 $\sigma$ 的消去、四条边的共同路径、1201 中可删减系数的确切位置，以及从归一化的参考方向恢复原方向的比较。
