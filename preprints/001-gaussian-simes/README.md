**English**　|　[中文](README.zh-CN.md)

# 001　Two-sided Gaussian Simes tests

## Two-sided Gaussian Simes tests in dimensions three and four

[Paper](low-dimensions/paper.pdf) · [Proof guide, citation and source](low-dimensions/README.md) · [Formal verification](../../statistics/gaussian-simes/formal/README.md)

Francis Xiatian Zhang · Research draft, revision 2 · 15 December 2026

The main result concerns three tests under the global null at all levels. Independent review is pending.

## Earlier drafts at small levels

[Two-pass argument](two-passes.pdf) · [Source](two-passes.typ) · [Revision 4](paper.pdf) · [Source](paper.typ) · [5% example](five-percent.pdf) · [Source](five-percent.typ)

The two-pass addendum improves the dimension exponent from $14/15$ to $19/20$ at sufficiently small levels. The older manuscripts use a separate revision sequence. Compile their Typst sources from this directory. The original Python package for those files was typst 0.13.5. For the current overview use Typst 0.15.2 in the repository root.

~~~sh
typst compile --no-pdf-tags overview.typ
~~~
