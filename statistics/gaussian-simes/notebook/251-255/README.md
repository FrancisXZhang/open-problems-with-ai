# 251–255 · Groups of nearly identical tests / 近重合检验组

[Main draft / 主稿](../250-fourteen-fifteenths.md) · [Checks / 复算](../../REPRODUCE.md) · [All notes / 笔记目录](../)

**Scope / 范围**　These drafts require sufficiently small $\alpha$. They give no numerical cutoff. The arguments await independent review.\
下述草稿都要求 $\alpha$ 充分小，尚无数值起点。一般猜想仍未解决。

## An equal-weight example / 一个等权例子

[Note 255, §3](255-block-transfer.md) allows any $m\ge 4/\alpha$. Set aside $N=\lfloor m\alpha/2\rfloor$ tests and split the rest as evenly as possible into two groups. Put $V=N/m$. Each group has a representative. For every member the distance $\sqrt{1-\rho^2}$ to its own representative must be at most $\alpha V/\sqrt{1+\log(1/V)}$.

For each of the $N$ remaining tests, take the larger of its two absolute correlations with the representatives. All these maxima must be at most $0.9$, and at least a fraction $\alpha^{1/10}$ must reach $1/4$. Under these assumptions the draft bounds the rejection probability by $\alpha-\alpha V\alpha^{57/100}$. The two representatives can have any correlation.

[第 255 篇第 3 节](255-block-transfer.md)允许任意大的等权系统。大多数坐标需要分成两组，各自非常接近组内代表。少量外围项与两个代表的最大绝对相关有上限，其中一部分还须达到下限。两代表之间的相关不限。

## Proof map / 证明路线

| Notes / 笔记 | Main step / 关键步骤 |
| --- | --- |
| [251](251-heavy-obstruction.md) · [252](252-anchor-integral.md) | A triple sum fails at exponent $0.937$. Conditioning on the central test recovers the leading term of the deficit in this example. 三元组直接求和失效，对中心只积分一次可恢复首项。 |
| [253](253-anchor-range.md) | With one dominant test, some of the remaining tests can be uncorrelated with it. 单一重坐标的充分条件。 |
| [254](254-block-integral.md) | Along a fixed Gaussian direction, the sets of other main tests exceeding it are nested. 固定残差后，按前缀质量限制新增的拒绝。 |
| [255](255-block-transfer.md) | Replace whole groups, controlling the total weight of the exceptional coordinates. 用偏离代表的总权重控制替换误差。 |

The proof uses [Note 217](../217-standalone.md) for the main tests. Allowing arbitrarily many remaining tests also uses the event estimate in [Note 197](../182-216/197-uniform-small.md). For $\log N\le\alpha^{-1/2}$ in the example, the calculation in Note 252 suffices in place of Note 197.\
主项控制依赖第 217 篇。外围项数不限的分支另依赖第 197 篇。上例在 $\log N\le\alpha^{-1/2}$ 时可用第 252 篇的条件积分。
