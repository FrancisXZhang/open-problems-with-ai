# Open Problems with AI

[Overview / 概览](overview.pdf) · [Contents / 目录](CONTENTS.md) · [History / 更新](history.md)

I started this project because I wanted to experience firsthand how AI explores the frontiers of knowledge. Sometimes the very counterexample that overturns a promising idea offers a clue about where to look next. Moments like these have made the exploration itself meaningful to me, even while the problem remains open.

我发起这个项目，是想亲身感受 AI 探索知识前沿的过程。有时，一个看似很有希望的思路被反例推翻了，而下一步的线索恰好就藏在这个反例里。这样的时刻让我越来越觉得，即使问题还没解开，探索本身就很有意义。

I chose the first question. OpenAI Codex developed the arguments, wrote the code and ran the initial checks.\
首个课题由我选定，推导、代码和初步核验由 OpenAI Codex 完成。

| No. | Statistics / 统计学 | Draft / 草稿 |
| --- | --- | --- |
| 001 | [Two-sided Gaussian Simes inequality / 双侧高斯 Simes 不等式](statistics/gaussian-simes/) | [Paper / 论文](preprints/001-gaussian-simes/low-dimensions/paper.pdf) · [Lean](statistics/gaussian-simes/formal/) |

**Three and four tests.** The [article and technical appendices](preprints/001-gaussian-simes/low-dimensions/) cover all levels for three tests. For four tests the draft covers two end intervals with arbitrary correlation, and all levels at rank at most two. [Verification scope](statistics/gaussian-simes/formal/) · [Earlier drafts](preprints/001-gaussian-simes/)

[论文与技术附录](preprints/001-gaussian-simes/low-dimensions/)给出三项全水平、四项任意相关的两端区间，以及四项秩至多二时的全水平论证。[中文平面证明](statistics/gaussian-simes/notebook/1230-1231/1231-planar.md) · [复算与核验范围](statistics/gaussian-simes/formal/)

The general problem remains open here. Formal verification is partial and independent review is pending. Credit for prior work belongs to its authors. I claim no priority.\
一般问题尚未在本项目解决。形式化核验只覆盖部分命题，草稿待独立复核。已有成果归原作者。我不主张学术优先权。
