[English](README.md)　|　**中文**

# 1063–1073　任意项数的逐行界，含 5% 一行的标准库复算

[笔记目录](../README.zh-CN.md) · [复算](../../REPRODUCE.zh-CN.md)

**任意检验项数**　任意正权重，水平至 5% · 相关绝对值至少 0.48。另有允许部分零相关的条件

## 原始记录

- [1063　按门槛首次出现的位置，控制反向过线产生的全部额外份额](1063-first-level.md)
- [1064　用正向规则的入选时刻控制份额余量](1064-entry-spread.md)
- [1065　中位数有上界时，直接按每个成员的入选位置计入余量](1065-entry-prices.md)
- [1066　把单行估计推广到整个显著性水平区间](1066-entry-range.md)
- [1067　任意项数的单行份额界与十七组显著性水平](1067-first-level-table.md)
- [1068　只用 Python 标准库核验 0.48 与 5% 这一行](1068-integer-row.md)
- [1069　允许每行有部分相关系数任取，包括零](1069-row-exceptions.md)
- [1070　低相关部分的截断、尾部和跨行合计](1070-exception-costs.md)
- [1071　允许每行有 1% 的权重与本行近乎不相关](1071-separated-rows.md)
- [1072　小相关接近零时分开比较两侧尾部](1072-separated-costs.md)
- [1073　不限制高斯检验项数的界](1073-first-guide.md)

## 核验材料

- [check_first_level.py](../checks/check_first_level.py)
- [first-level-checks.txt](../results/first-level-checks.txt)
- [check_first_integer.py](../checks/check_first_integer.py)
- [first-integer-checks.txt](../results/first-integer-checks.txt)
- [check_sparse_exceptions.py](../checks/check_sparse_exceptions.py)
- [sparse-exceptions-checks.txt](../results/sparse-exceptions-checks.txt)
- [check_row_gaps.py](../checks/check_row_gaps.py)
- [row-gaps-checks.txt](../results/row-gaps-checks.txt)
