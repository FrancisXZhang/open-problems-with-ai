[English](README.md)　|　**中文**

# 三项与四项双侧高斯 Simes 检验

**Francis Xiatian Zhang** · 研究草稿第二版 · 2026 年 12 月 15 日

[下载中文全文](paper.zh-CN.pdf) · [阅读中文正文](paper.zh-CN.md) · [文献比较](../../../statistics/gaussian-simes/REFERENCES.zh-CN.md) · [复算指南](../../../statistics/gaussian-simes/REPRODUCE.zh-CN.md) · [形式化核验](../../../statistics/gaussian-simes/formal/README.zh-CN.md)

当所有原假设都成立时，三项双侧高斯检验得到的 Simes 合并 p 值能否在任意显著性水平控制误报概率？本文给出一份计算机辅助证明草稿。论证允许正负相关混合和奇异矩阵，仍待独立复核。

| 项数 | 相关矩阵 | 覆盖的水平 | 论证位置 |
| --- | --- | --- | --- |
| 3 | 任意 | $0<\alpha<1$ | 第 3–7 节，附录 A1–A3 |
| 4 | 任意 | $0<\alpha\le0.05$ 或 $0.9999\le\alpha<1$ | 第 8–9 节，附录 B、C |
| 4 | 秩至多为二 | $0<\alpha<1$ | 第 10–14 节及四项低水平结果 |

这些范围内，等号条件是合并完全相同的 p 值后各组独立。四项任意相关在中间水平的结论、一般项数的猜想仍未在本项目解决。第 2 节对照了相关工作，特别是已有的四项低水平论证。

## 引用

Francis Xiatian Zhang（2026）。《三项与四项双侧高斯 Simes 检验》。研究草稿第二版，12 月 15 日。

[下载 BibTeX](paper.bib) · [仓库引用信息](../../../CITATION.cff) · [课题主页](../../../statistics/gaussian-simes/README.zh-CN.md)

我出于个人兴趣选择问题并确定研究方向，想亲身体验 AI 探索知识前沿的过程。OpenAI Codex 完成推导、写作、编程和初步核验。已有工作归原作者，本项目不主张学术优先权。

## 核验与排版

第 15 节逐项说明 17 份计算记录、Lean 核验范围和仍需审阅的数学步骤。附录保留原始笔记编号。验证程序请按[复算指南](../../../statistics/gaussian-simes/REPRODUCE.zh-CN.md)单独运行。

在完整仓库的本目录中使用 Node.js 22、npm、Python 3、Chrome 或 Chromium，以及 Liberation 和思源宋体、黑体对应的 Noto CJK SC 字体。可通过环境变量 CHROME 和 PYTHON 指定可执行文件。仅检查模式解析公式并核对本地链接。最后一行生成两份单语 PDF，字体和浏览器版本可能影响分页。

~~~sh
npm ci --ignore-scripts
python3 -m pip install pikepdf==9.11.0
node build.cjs --check
node build.cjs
~~~
