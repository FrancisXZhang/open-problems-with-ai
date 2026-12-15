[English](README.md)　|　**中文**

# 370–376 · 与维数无关的相关上限

[主结论](375-fixed-radius.md) · [奇异情形](376-spectral-remainder.md) · [复算](../../REPRODUCE.zh-CN.md)

**局部证明草稿，待独立复核**

先选定独立噪声的方差下界 $\xi$ 和显著性水平的上限 $\alpha_*$。草稿给出一个只依赖这两个参数的正数 $\eta$。检验数增加时，同一个相关上限仍然适用。

$$
 R\succeq \xi I,\qquad \max_{i\ne j}|R_{ij}|\le\eta
 \quad\Longrightarrow\quad
 \Pr(\exists k:\ p_{(k)}\le k\alpha/m)\le\alpha .
$$

例如固定 $\alpha_*=0.05$，相同条件同时覆盖 1% 与 5%。$\eta$ 尚未数值化，可能极小，并可能随 $\alpha_*$ 趋近 1 而缩小。第 376 篇另给容许奇异矩阵的充分条件。

| 笔记 | 推导 |
| --- | --- |
| [370](370-continuous-prefix.md) → [371](371-poisson-survival.md) | 将连续比较接到泊松计数 |
| [372](372-first-bin.md) → [373](373-survival-slices.md) | 估计首个区间带来的余量 |
| [374](374-poisson-bound.md) → [375](375-fixed-radius.md) | 合并不同水平和维数的估计 |
| [376](376-spectral-remainder.md) | 放宽到部分奇异矩阵并构造例子 |

复算覆盖部分离散和代数步骤。本项目尚未解决一般猜想。
