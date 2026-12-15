# 001 · Two-sided Gaussian Simes tests / 双侧高斯 Simes 检验

[Full paper / 完整论文](low-dimensions/paper.pdf) · [Source and appendices / 正文与附录](low-dimensions/) · [Formal verification / 形式化范围](../../statistics/gaussian-simes/formal/)

**15 December 2026**　The [article on dimensions three and four](low-dimensions/) includes full technical appendices and the equality cases. Computer-assisted draft, pending independent review.

**2026 年 12 月 15 日**　[三项与四项的论文](low-dimensions/)包含中文技术附录与等号分类。计算机辅助证明草稿，待独立复核。

## Earlier manuscripts at small levels / 早期小水平稿件

[Outline / 英文提纲](two-passes.pdf) · [Source / 源文件](two-passes.typ) · [中文证明](../../statistics/gaussian-simes/notebook/262-267/267-two-pass.md) · [Checks / 复算](../../statistics/gaussian-simes/REPRODUCE.md)

13 December 2026 · Research draft · Independent review pending\
2026 年 12 月 13 日 · 研究草稿 · 待独立复核

The two-page addendum extends [Revision 4](paper.pdf) from $14/15$ to $19/20$. Both require sufficiently small levels. The [project page](../../statistics/gaussian-simes/) states the full question.\
两页补充稿将[第四版](paper.pdf)的指数从 $14/15$ 提高到 $19/20$。两版均要求水平充分小。完整问题见[项目页](../../statistics/gaussian-simes/)。

[5% example / 一页算例](five-percent.pdf) · [Source / 源文件](five-percent.typ) · [Derivation / 推导](../../statistics/gaussian-simes/notebook/268-276/276-five-percent.md)

## Build earlier manuscripts / 编译早期稿件

Run from the repository root. The archived files were built with the Python package `typst==0.13.5`. The updated catalogue uses typst 0.15.2. The overview uses Noto Serif CJK SC and Noto Sans CJK SC for Chinese.\
在仓库根目录运行以下命令。更新后的目录用 typst 0.15.2 编译。概览中文使用思源宋体及思源黑体的 Noto CJK 版本。

~~~sh
typst compile --no-pdf-tags overview.typ
typst compile preprints/001-gaussian-simes/five-percent.typ
typst compile preprints/001-gaussian-simes/paper.typ
typst compile preprints/001-gaussian-simes/two-passes.typ
~~~
