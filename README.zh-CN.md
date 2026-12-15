[English](README.md)　|　**中文**

# 用 AI 探索开放问题

我发起这个项目，是想亲身感受 AI 探索知识前沿的过程。最让我感兴趣的是，一个看似合理的论证在哪里失效，又能从中看出什么新的线索。

[研究目录](CONTENTS.zh-CN.md) · [更新记录](history.zh-CN.md) · [如何引用](preprints/001-gaussian-simes/low-dimensions/README.zh-CN.md#引用)

## 001　三项与四项双侧高斯 Simes 检验

**Francis Xiatian Zhang** · 2026 年 12 月 15 日 · 研究草稿第二版

[阅读中文论文](preprints/001-gaussian-simes/low-dimensions/paper.zh-CN.pdf) · [证明与复算](preprints/001-gaussian-simes/low-dimensions/README.zh-CN.md) · [Lean 4 核验](statistics/gaussian-simes/formal/README.zh-CN.md) · [BibTeX 引文](preprints/001-gaussian-simes/low-dimensions/paper.bib)

当所有原假设都成立时，联合检验会多频繁地误报？这份计算机辅助证明草稿的主结果覆盖**三项检验、任意相关矩阵和全部显著性水平**，包括奇异矩阵。四项检验在平面情形下也覆盖全部水平，去掉秩限制后覆盖两端区间。

一般双侧高斯 Simes 猜想尚未在本项目解决。[核验范围表](statistics/gaussian-simes/formal/README.zh-CN.md)列出了机器实际检查的命题。完整数学论证仍待独立复核。

### 三个传感器的整体误报率

假设机器人同时检查电机的温度、振动和电流。电机正常时，每个传感器的误报率都是 5%。如果三项检验相互独立，只要一项报警就判为异常，那么一次检查的整体误报率约为 **14.26%**，计算方法是 1 − 0.95³。

Simes 检验把三个双侧 p 值合成一个。**在全部显著性水平下都有效**，意思是事先把报警门槛定为 5%，整体误报率就不超过 5%。定为 1%，就不超过 1%。换成其他预先选定的水平，同样成立。草稿的前提是设备正常时，三个检验统计量联合服从高斯分布，且各自服从标准正态分布。它们之间可以正相关或负相关，使用时无须知道具体的相关系数。

<details>
<summary>为什么两个读数合起来能在 5% 的水平下触发警报？</summary>

假设三个 p 值从小到大依次为 0.020、0.030 和 0.800。把每个 p 值乘以 3 再除以它的排名，取最小值。

**min(3 × 0.020, 1.5 × 0.030, 0.800) = 0.045**

最小的 p 值 0.020 高于第一道门槛 0.05/3（约 0.0167），而第二小的 p 值 0.030 低于第二道门槛 2 × 0.05/3（约 0.0333）。因此，两项读数合起来足以在 5% 水平触发警报。如果事先选的是 1%，这组读数就不会触发警报。

这项保证只针对事先选好的三个信号做一次联合检查。要定位哪个信号发生了变化，或控制长时间连续监测中的误报率，还需要另外分析。

</details>

### 分工与署名

我选择问题并确定这次个人探索的方向。推导、论文撰写、编程和初步核验由 OpenAI Codex 完成。[相关工作](statistics/gaussian-simes/REFERENCES.zh-CN.md)列出了与其他研究重叠的部分。我不主张学术优先权。

[课题索引](statistics/gaussian-simes/README.zh-CN.md) · [研究笔记](statistics/gaussian-simes/notebook/README.zh-CN.md) · [提示词摘录](statistics/gaussian-simes/PROMPTS.zh-CN.md) · [一页概览](overview.zh-CN.pdf)
