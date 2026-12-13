# 001 · The two-sided Gaussian Simes inequality at small levels

[Outline / 英文提纲](two-passes.pdf) · [Source / 源文件](two-passes.typ) · [中文证明](../../statistics/gaussian-simes/notebook/262-267/267-two-pass.md) · [Checks / 复算](../../statistics/gaussian-simes/REPRODUCE.md)

13 December 2026 · Research draft · Independent review pending\
2026 年 12 月 13 日 · 研究草稿 · 待独立复核

The two-page addendum extends [Revision 4](paper.pdf) from $14/15$ to $19/20$. Both require sufficiently small levels. The [project page](../../statistics/gaussian-simes/) states the full question.\
两页补充稿将[第四版](paper.pdf)的指数从 $14/15$ 提高到 $19/20$。两版均要求水平充分小。完整问题见[项目页](../../statistics/gaussian-simes/)。

[5% example / 一页算例](five-percent.pdf) · [Source / 源文件](five-percent.typ) · [Derivation / 推导](../../statistics/gaussian-simes/notebook/268-276/276-five-percent.md)

## Build / 编译

Run from the repository root with Typst 0.13.1. The archived files were built with the Python package `typst==0.13.5`. The overview uses Noto Serif CJK SC and Noto Sans CJK SC for Chinese.\
以下命令使用 Typst 0.13.1，在仓库根目录运行。概览中文使用思源宋体及思源黑体的 Noto CJK 版本。

~~~sh
typst compile overview.typ
typst compile preprints/001-gaussian-simes/five-percent.typ
typst compile preprints/001-gaussian-simes/paper.typ
typst compile preprints/001-gaussian-simes/two-passes.typ
~~~
