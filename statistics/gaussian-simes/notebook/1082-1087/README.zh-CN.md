[English](README.md)　|　**中文**

# 1082–1087　每组移动一个坐标，在权重与相关条件下同时放开组数和组内项数

[笔记目录](../README.zh-CN.md) · [复算](../../REPRODUCE.zh-CN.md)

**组数和组内项数均不限**　水平至 5%，组间独立 · 等组权时同组相关绝对值至少 0.87 即可，另有不等组权条件

## 原始记录

- [1082　每个独立组只移动一个高斯坐标](1082-reference-shift.md)
- [1083　每组同号规则的余量，按组内权重归一化](1083-coherent-margin.md)
- [1084　只限制组数、最小组权重和组内相关的 31 组参数](1084-weight-table.md)
- [1085　按成功集的权重分段，控制参考坐标移动的概率代价](1085-local-shift.md)
- [1086　同时放开独立组数、组内项数和秩](1086-unbounded-groups.md)
- [1087　组数和组内项数都可任意大](1087-reference-guide.md)

## 核验材料

- [check_coherent_groups.py](../checks/check_coherent_groups.py)
- [coherent-groups-checks.txt](../results/coherent-groups-checks.txt)
