# Two-sided Gaussian Simes tests in dimensions three and four

**三项与四项双侧高斯 Simes 检验**　·　15 December 2026　·　Computer-assisted draft / 计算机辅助证明草稿

[Full paper / 完整论文](paper.pdf) · [Main text / 正文](paper.md) · [Lean and Z3 / 形式化范围](../../../statistics/gaussian-simes/formal/) · [中文平面证明](../../../statistics/gaussian-simes/notebook/1230-1231/1231-planar.md) · [Earlier work / 早期稿件](../)

All hypotheses are null. The tests have standard Gaussian margins and use two-sided p-values. The draft gives arguments for the following ranges, including singular matrices and arbitrary signs. In these ranges equality is characterized by independence after merging identical p-values.

全部原假设成立，各项标准正态，使用双侧 p 值。下表各情形都允许奇异矩阵和任意相关符号。草稿还给出等号条件，即合并相同 p 值后各组独立。

| Tests / 项数 | Correlation / 相关条件 | Levels / 显著性水平 | Read / 阅读 |
| --- | --- | --- | --- |
| 3 | Unrestricted / 任意 | $0<\alpha<1$ | [§§3–4](paper.pdf#page=4) · [附录 A](paper.pdf#page=15) |
| 4 | Unrestricted / 任意 | $0<\alpha\le0.05$ or $0.9999\le\alpha<1$ | [§§5–6](paper.pdf#page=6) · [附录 B](paper.pdf#page=34) · [附录 C](paper.pdf#page=60) |
| 4 | Rank at most two / 秩至多二 | $0<\alpha<1$ | [§§7–11](paper.pdf#page=8) · [程序输出](../../../statistics/gaussian-simes/notebook/results/flat-mesh.txt) |

**Status.** Independent review is pending. The unrestricted conjecture remains unresolved in this project. The [formal verification ledger](../../../statistics/gaussian-simes/formal/) states the assumptions of each machine-checked step. No end-to-end Gaussian proof is claimed.

**状态。** 尚待独立复核。一般猜想未在本项目解决。Lean 证明覆盖列明的部分，完整高斯概率论证仍依赖正文、技术附录与外部程序。

The 85-page PDF contains the English article and Chinese abstract on pp. 1–14. The Chinese appendices on pp. 15–85 are typeset from 43 numbered source notes with local notation and links to the calculations. [Appendix D](paper.pdf#page=67) supplies auxiliary results.

85 页 PDF 的前 14 页为英文正文、中文摘要和导读。后 71 页是按原编号编入的 43 篇中文证明笔记，保留各篇局部记号、程序入口和更正记录。[附录 D](paper.pdf#page=67)收录辅助推导。

## Reproduce the numerical checks / 复算数值证书

From the repository root, with Python 3.10+, a C++17 compiler and Python assertions enabled, use the following commands. Set CXX to the compiler executable if necessary. The check runs 17 distinct programs and compares outputs against the stored records. The two planar programs are included. There is no simulation step.

从仓库根目录执行，使用 Python 3.10 以上及 C++17 编译器，保留 Python 断言。以下命令核对 17 份记录，包括两份平面核验。无需随机模拟。

~~~sh
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install python-flint==0.9.0
cd statistics/gaussian-simes
python3 -B replay.py --paper
~~~

For Lean 4.24.0, the five Z3 checks and byte-for-byte regeneration of the two coverage lists, follow [formal/README.md](../../../statistics/gaussian-simes/formal/README.md). For detailed branches see the [proof notes](../../../statistics/gaussian-simes/notebook/) and [replay guide](../../../statistics/gaussian-simes/REPRODUCE.md).

Lean 4.24.0、五个 Z3 子问题和区间表的重新生成见[形式化说明](../../../statistics/gaussian-simes/formal/README.md)。各分支可从[复算指南](../../../statistics/gaussian-simes/REPRODUCE.md)追溯。

## Rebuild the PDF / 生成论文

Run in this directory in a full checkout with Node.js 22, npm, Chrome or Chromium, Liberation fonts and Noto Serif and Sans CJK SC. Set the CHROME environment variable to the browser executable if needed. The build uses the locked dependencies and local Markdown. The check-only mode parses every formula and resolves relative links without opening the browser. Font and browser versions can affect pagination and PDF metadata.

在完整仓库的本目录执行，使用 Node.js 22、npm、Chrome 或 Chromium 以及上述字体。必要时设置 CHROME 指向浏览器可执行文件。仅检查模式会解析公式并检查相对链接。字体和浏览器版本可能影响分页与 PDF 元数据。

~~~sh
npm ci --ignore-scripts
node build.cjs --check
node build.cjs
~~~

The initiator selected this problem out of personal interest in experiencing AI-assisted research. OpenAI Codex developed the arguments, wrote the text and code and ran the initial checks. Credit for earlier work belongs to its authors. No claim of priority is made.

发起人出于个人兴趣选择问题，想亲身体验 AI 探索知识前沿的过程。推导、文章、代码与初步核验由 OpenAI Codex 完成。已有成果归原作者，发起人不主张学术优先权。
