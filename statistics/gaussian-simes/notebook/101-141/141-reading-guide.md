# 141　哪些结论能同时检验，哪些地方仍需反查

2026-12-13。以下是本地研究中的局部证明草稿，尚未独立审查或形式验证。全局问题没有解决，也没有找到严格反例。有限程序只核对特定恒等式或数值界。

## 一个能直接说清的统计例子

把 $m$ 个独立标准正态各减去这批数据的样本均值，再除以 $\sqrt{1-1/m}$。每项仍是标准正态，任意两项的相关为 $-1/(m-1)$，整组的和恒等于零。用这 $m$ 项做双侧 Simes 检验，记全局零假设下至少一次误报的概率为 $F_m(\alpha)$。

- [135](135-flat-kernel.md) 的草稿给出充分大 $m$ 后，对所有 $0<\alpha<1$ 同时有 $F_m(\alpha)<\alpha$。没有给出“充分大”是多少。
- [139 第 6 节](139-weak-pair-expansion.md) 的独立路线给出
$$
\lim_{m\to\infty}\frac{m^2}{\log m}\{0.05-F_m(0.05)\}
=C,\qquad C\approx0.007345949916575433 .
$$
[区间计算](../results/weak-pair-checks.txt) 核对的是 $C$ 所对应的显式级数。它给不出某一指定 $m$ 的误报概率区间。这个例子里 $R$ 的最小特征值为零，因此不能只用 [129](129-bounded-spectrum.md) 的有界条件数结果。

## 三组假设要分开看

以下均为等权、全局零假设、双侧联合高斯。结果均要求项数充分大，常数尚未数值化。表中 $P$ 表示正交投影，$r$ 表示最大两两绝对相关。

| 草稿 | 相关条件 | 水平 | 可以怎样接近边界 |
|---|---|---|---|
| [129](129-bounded-spectrum.md) | 条件数不超过预先固定的常数 | 全部 | 有正特征值下界，允许每对都相关 |
| [137](137-weaker-projection.md) | $\ell(I-P)\preceq R\preceq L I$，$P$ 秩有固定上界，$\max_i P_{ii}\le c_0/\log m$ | 全部 | 允许少数精确约束，其方向须足够分散 |
| [139 式 (2)](139-weak-pair-expansion.md) | $r\le c_a/(\log m)^2$ | 任意固定 $a<1$ 下的全部 $0<\alpha\le a$ | 无秩、最大特征值或非零相关个数的额外限制 |

第三行也有更精细的首项公式 [139 式 (1)](139-weak-pair-expansion.md)，要求 $r\log^2(m/\alpha)\to0$。例如可取 $m=2n$，检验一组 $n$ 个独立标准正态和它们的 $n$ 个正交 Walsh 变换，$n$ 为 2 的幂。变换矩阵的元素为 $\pm1/\sqrt n$。此时 $r=1/\sqrt n$，$R$ 的秩为 $n$，零特征值也有 $n$ 个，$S_2=\sum_{i<j}R_{ij}^2=n$。对固定 $0<\alpha<1$，式 (1) 给 $\alpha-F_R\sim 2B(\alpha)\alpha^2\log m/m$。第三行也允许最大特征值发散，例如 $m$ 项等相关为 $1/\sqrt m$。不能用第三行的全秩自由度与第二行的全水平覆盖拼成原猜想。

## 推荐的审查顺序

1. **先审查较短的 [138](138-low-rank-cutoff.md)、[139](139-weak-pair-expansion.md)。** 先把超过某个门槛的 p 值合并成同一符号，再做有限差分。138 式 (1) 先按不超过门槛的坐标数截断，再换成对均匀测度中心化的项。后一个转换也有误差。第一遍可以只看 139 第 2 节的单对计算，回查 [105](105-independent-pair.md) 及 [107](107-spectrum-audit.md)，然后检查 138 中提前截断排名和按子阵提取系数有没有改变单对项。所有依赖 $a$ 的截点都在取序列前固定。
2. **再看全水平结果。** 有界条件数的复核路线见 [130](130-audit.md)。[131](131-projected-noise.md) 至 [135](135-flat-kernel.md) 引入固定条数的分散高斯约束。重点检查傅里叶反演中高频部分的 $1-\alpha$ 因子、频率球上复平移的全部次数估计、例外事件上补回低次项的顺序。只对原始条件概率用非负性。[136](136-ridge.md) 在临时加独立噪声时通过给定一项的值获得保持 $1-\alpha$ 的比较。[137](137-weaker-projection.md) 再放宽对角条件。
3. **最后核查 [140](140-critical-pair.md)。** 该篇的前两条极限只谈二次系数。第 4 节才给出把这个系数乘相关平方和作为完整概率首项的充分条件。$\alpha$ 趋于 1 时，不能直接套 139 的固定水平推导。

[Wei 的定理 S5.2](https://arxiv.org/pdf/2611.40273#page=32) 涉及每个固定维数的独立邻域。[Zhang 的预印本](https://arxiv.org/abs/2611.02513) 涉及任意相关的固定维数小水平条件以及若干相关图、独立块条件。这里的比较仅作定位，未经穷尽查新，未断言任何草稿首创。

## 复现和证据边界

~~~sh
# 从仓库根目录执行
cd statistics/gaussian-simes/notebook/checks
python3 guard.py -- python3 audit_projection.py
python3 guard.py -- python3 audit_ridge.py
python3 guard.py -- python3 audit_cutoff.py
python3 guard.py -- env OPENBLAS_NUM_THREADS=1 python3 certify_weak_pair.py
~~~

前面三项只用 Python 标准库。最后一项用 python-flint 的 Arb 实球运算，命令中的临时路径是本次使用的安装位置。

| 程序与输出 | 检查内容 |
|---|---|
| [傅里叶平移](../checks/audit_projection.py) 与 [输出](../results/projection-checks.txt) | 单变量倾斜矩 90 个、插值 224 个、5 个奇异矩阵上的 1,589 个复平移恒等式，其中 764 个包含精确抵消 |
| [独立噪声](../checks/audit_ridge.py) 与 [输出](../results/ridge-checks.txt) | 54,168 个条件协方差条目，4,224 个条件均方变化界，36 种有理谱及投影顺序 |
| [截断](../checks/audit_cutoff.py) 与 [输出](../results/cutoff-checks.txt) | 81 个二次系数由完整概率多项式的前向差分和外部排名积分分别计算，3,200 个固定符号与中心化展开的变换核对 |
| [级数常数](../checks/certify_weak_pair.py) 与 [输出](../results/weak-pair-checks.txt) | 对 5% 例子中显式级数的前 67 档作实球求和，其余以几何尾界包住 |

这些程序不能证明极限交换、一致性或一般猜想。它们由同一研究过程编写和复核。一般小维数、未受限的强相关、集中在少数位置的奇异方向，以及在水平靠近 1 时有许多精确约束的模型，均有尚未覆盖的范围。
