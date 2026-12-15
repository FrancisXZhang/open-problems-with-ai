[English](README.md)　|　**中文**

# 1157–1171　集中组之外的不等权重

[笔记目录](../README.zh-CN.md) · [复算](../../REPRODUCE.zh-CN.md)

**外部权重不等**　第一种情形覆盖全部水平，第二种须固定小于 1 的上限 · 一个集中组且外部占比有下界，或至多两个大组且外部方向分离。外部项数上限固定，总权重充分小

## 原始记录

- [1157　外部权重比例可趋零时，先保留指数尺度的分离](1157-logarithmic-weights.md)
- [1158　权重比例悬殊时，两类共同尾部仍有可量化的损失](1158-pair-reserve.md)
- [1159　先计未入选的成员，再计它们推高门槛造成的额外损失](1159-band-refinement.md)
- [1160　中心区间很窄时，用始终落在两道门槛之间的一项补足余量](1160-band-separation.md)
- [1161　在外部最小质量占比可能趋零时合并同类项](1161-variable-collapse.md)
- [1162　外部各项的权重比例可以小到总权重的一个正幂](1162-power-fractions.md)
- [1163　外部各项权重任意不平衡，先排除对正极限质量有明显投影的项](1163-single-addition.md)
- [1164　有正极限质量时，对趋零项选择比较尺度](1164-interior-scales.md)
- [1165　总水平留在内点时，估计与原集合一起成功的概率](1165-interior-promotion.md)
- [1166　对重叠和新增矩形保留相同的不拒绝比例](1166-interior-overlap.md)
- [1167　至多两个主要方向和任意相对权重的分离小项](1167-separated-boundary.md)
- [1168　多个集中组和权重趋零的有限个外部项，内点水平](1168-multiple-means.md)
- [1169　多个集中组和任意权重的有限个外部项，低水平](1169-multiple-tails.md)
- [1170　两个集中组之外，允许若干权重任意不平衡的分离项](1170-two-with-exceptions.md)
- [1171　集中组之外的权重可以相差多大](1171-unequal-guide.md)

## 核验材料

- [check_unequal_exceptions.py](../checks/check_unequal_exceptions.py)
- [unequal-exceptions-checks.txt](../results/unequal-exceptions-checks.txt)
- [unequal-exceptions-grid.txt](../results/unequal-exceptions-grid.txt)
