[English](README.md)　|　**中文**

# 355–361 · 对数尺度的弱相关

[结论](361-bounded-moment.md) · [算例](360-one-moment.md) · [复算](../../REPRODUCE.zh-CN.md)

**局部草稿，待独立复核**

固定任意 $C>0$ 和 $0<a<1$。不同检验之间只要求 $|\rho_{ij}|\le C/\log m$，允许任意正负号和奇异阵。草稿给出以下结论，对充分大的 $m$ 和所有 $0<\alpha\le a$ 同时成立。

$$
 \Pr(\exists k:\ p_{(k)}\le k\alpha/m)
 \le \alpha-c_{a,C}(\alpha/m)^2\log(m/\alpha)\sum_{i<j}\rho_{ij}^2 .
$$

第 361 篇还允许一个指数平均有界，因而少量相关可以不随维数变小。第 360 篇给出了双块例子。起始维数和常数未知，一般有限维和强相关情形仍未解决。

| 笔记 | 推导 |
| --- | --- |
| [355](355-smoothing-moments.md) → [356](356-smooth-event.md) | 比较真实计数与平滑过程 |
| [357](357-terminal-gain.md) | 最后一段过线仍能取得余量 |
| [358](358-two-pins.md) → [359](359-shares-transfer.md) | 固定两个极端值并扣除重复计数 |
| [360](360-one-moment.md) → [361](361-bounded-moment.md) | 合并各段，放宽平均值上限 |

第 361 篇第 6 节给出了可额外添加的任意相关高斯检验数量的充分条件，允许复制，数量受显著性水平限制。

复算覆盖离散和代数步骤，解析估计仍需复核。
