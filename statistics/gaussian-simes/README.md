# 双侧高斯 Simes 猜想研究记录
# Research log on the two-sided Gaussian Simes conjecture

[中文](#中文) · [English](#english) · [Proof guide](GUIDE.md) · [证明与证据 / Evidence](#evidence) · [发起人的提示词 / Initiator’s prompts](PROMPTS.md) · [复算 / Reproduction](REPRODUCE.md) · [文献 / References](REFERENCES.md) · [完整笔记 / Notebook](notebook/README.md)

**2026-12-13 · 探索中 / In progress**

## 中文

我出于个人对前沿 AI 能力的兴趣发起了这次尝试。我对这一领域只有大致了解。我的问题很简单，如果给 AI 一道真正的数学开放题，它能自己走多远？我希望留下足够具体的记录，让其他人能亲手检查。

**工作归属。** 仓库发起人提出实验，选定研究目标，要求逐步核验。**OpenAI Codex** 进行了文献查找、数学推导、证明撰写、编程、计算和初步检查。所用已有定理与方法的贡献归原作者。本人不主张对这些成果的个人学术贡献或优先权。没有确认下列推导的首创性，也没有完成独立审查。

**目前没有得到一般证明或严格反例。** 下方给出的局部结论均为 AI 撰写的证明草稿。区间程序能验证若干明确的数值不等式，模型自检不能代替独立复核。

问题来自多重检验。所有原假设都成立时，许多彼此相关的检验一起做，整组误报的概率能否始终不超过预先设定的水平？允许任意相关符号和奇异相关矩阵。正式表述见下方。

## English

I started this experiment out of personal curiosity about what frontier AI can do. I had only a broad understanding of the subject. I wanted to find out how far an AI could take a real open problem and leave a record detailed enough for others to check for themselves.

**Contributions.** The repository owner initiated the experiment, selected the research goal, and requested step-by-step verification. **OpenAI Codex** searched the literature, developed the arguments, drafted the proofs, wrote the programs, ran the computations, and performed the initial checks. Credit for existing results and methods belongs to their original authors. I make no personal claim to scholarly credit for their work or to priority. Originality has not been established and the drafts have not been independently reviewed.

**This project has neither a general proof nor a certified counterexample.** The partial results below are AI-generated proof drafts. Interval calculations certify specific numerical inequalities. Independent review of the mathematical arguments is still needed.

Under the global null, can the probability of a false rejection by the combined test ever exceed the nominal level? The question includes singular matrices and correlations of either sign.

## 问题 / Question

对任意有限检验数和半正定相关矩阵，令 / For any finite number of tests and any positive semidefinite correlation matrix, let

$$
m\ge 1,\quad R\succeq 0,\quad R_{ii}=1,\quad Z\sim N_m(0,R),\quad
p_i=2\Phi(-|Z_i|).
$$

将 p 值升序排列。能否证明或严格推翻下式？ / Sort the p-values in increasing order. Prove the following or give a certified counterexample.

$$
\Pr\left\{\exists k\in\{1,\ldots,m\}:\ p_{(k)}\le k\alpha/m\right\}\le\alpha
\qquad (0<\alpha<1).
$$

## Evidence

**最新草稿 / Latest draft**

[第 223 篇](notebook/223-halfplus.md) 提出，当水平 $\alpha$ 充分小且 $m\le\alpha^{-101/200}$ 时，允许奇异和任意符号相关的精确上界。尚未给出具体的水平起点。它不能回答固定在 5% 时的任意项数问题。  
[Note 223](notebook/223-halfplus.md) proposes the exact bound for sufficiently small $\alpha$ and $m\le\alpha^{-101/200}$ with arbitrary correlation signs and rank. The cutoff has no numerical value yet. This leaves the question at a fixed level such as 5% open for unrestricted dimensions.

[英文论证导读 / English proof guide](GUIDE.md) · [七项代数检查 / Seven algebraic checks](notebook/halfplus-lemmas.smt2) · [复算 / Replay](REPRODUCE.md)

**其他方向 / Selected earlier directions**

| 阅读入口 / Read first | 主张及范围 / Proposed claim and scope | 核验范围 / What was checked |
| --- | --- | --- |
| [178 · 高度相关 / Highly correlated tests](notebook/178-explicit-cone.md) | 若每对相关系数的平方至少为 0.9991，草稿覆盖任意项数、秩和水平。<br>The draft covers all test counts, ranks, and levels when each squared correlation is at least 0.9991. | [区间程序 / Interval code](notebook/certify_cone.py) · [160 / 320 bit results](notebook/cone-checks.txt). Only the scalar bounds are certified. |
| [179](notebook/179-planar-regression.md) · [180](notebook/180-arc-order.md) · [181 · 平面条件概率 / Planar conditional probabilities](notebook/181-planar-criterion.md) | 给出下尾条件正依赖的候选充要条件。条件失败时，Simes 仍可能成立。<br>A proposed criterion for lower-tail conditional positive dependence. The Simes bound can still hold when the condition fails. | [圆弧检查 / Arc check](notebook/check_planar_order.py) · [369,841 intervals](notebook/planar-order-checks.txt). Floating-point diagnostics only. |
| [174](notebook/174-core.md) · [175](notebook/175-exterior.md) · [176](notebook/176-band.md) · [177 · 一条主线 / One dominant direction](notebook/177-small-anchor.md) | 大部分质量集中且所有方向与主线有相关下界。<br>Most weight is concentrated and absolute correlations with a reference direction have a positive lower bound. | 尚未给出通用数值半径。<br>No usable universal radius is supplied. |
| [171 · 平面 5% / Planar tests at 5%](notebook/171-free-tail.md) · [172](notebook/172-angle-certificate.md) | 同一平面内，至少 90% 的权重位于宽 25° 的同一段无向角。<br>At least 90% of the weight lies within one 25° arc of unoriented lines in a single plane. | [参数核验 / Constants](notebook/free-tail-fine.txt) · [算例 / Examples](notebook/plane-extra-checks.txt) |
| [85 · 一条失败的加强 / A failed strengthening](notebook/85-acceptance-average.md) | 单项接受份额的加强可失败。<br>A stronger coordinatewise acceptance bound can fail. | [区间记录 / Certificate](notebook/acceptance-average-checks.txt). It does not refute the main conjecture. |

### 如何读平面判据 / Reading the planar criterion

对同一平面中不同的无向投影直线，固定一条参考线 $i$，重复直线只计一次。第 181 篇试证，对每个 p 值递增事件 $D$，下式左侧的条件概率随 $t$ 不减，当且仅当右侧的和至多为 1。  
For distinct unoriented projection lines in a plane, fix a reference line $i$ and count each line once. Note 181 proposes the equivalence

$$
\left[\text{for every increasing }D,\quad t\mapsto\Pr(D\mid p_i\le t)
\text{ is nondecreasing}\right]
\quad\Longleftrightarrow\quad
\sum_{j\ne i}\sqrt{1-\rho_{ij}^2}\le1 .
$$

这判定的是一种充分条件。即使所有线都在很小的角度范围内，增加不同方向的数量仍可能使这个和超过 1。第 179 篇给出了例子。  
This property is sufficient for Simes control when it holds at each reference line. Even within a narrow arc, adding distinct directions can make the sum exceed 1. Note 179 gives examples.

### 待解步骤 / Open steps

- 如何处理平面中违反上述条件、方向分布又不受限制的情形？ / How can one handle general planar configurations that fail the conditional criterion?
- 如何同时处理任意秩、任意水平和与主方向近乎正交的剩余项？ / How can the argument accommodate arbitrary rank and level together with nearly orthogonal outliers?
- 哪些局部推导能经受独立复核？哪些与已有工作等价？ / Which arguments survive independent review, and which are equivalent to earlier work?

[完整研究日志](notebook/README.md)保留了中文原稿、推导之间的依赖、失败的辅助命题和历史核验记录。较早的笔记可能被后续推导修订。  
The [full notebook](notebook/README.md) preserves the original Chinese drafts, dependencies, failed auxiliary claims, and historical checks. Later entries may revise earlier ones.
