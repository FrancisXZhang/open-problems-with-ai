# 310–312 · Two common factors at 5% / 两个共同因素下的 5% 检验

[Result and 13 cases / 结论与条件表](312-two-factors.md) · [Checks / 复算](../../REPRODUCE.md)

**Partial result, pending review / 局部草稿，待独立复核**

Suppose two common Gaussian factors explain 80% to 90% of each statistic’s variance. Their directions can vary freely. Let $S$ be the correlation matrix of the Gaussian residuals, which are independent of the factors. The draft gives a finite bound under the global null.

两个共同高斯因素解释每项方差的 80% 至 90%，各项的载荷方向任取。残差向量与共同因素独立，其相关矩阵 $S$ 可以奇异。所有原假设成立时，草稿给出

$$
m\ge10\,000\,\lambda_{\max}(S)
\quad\Longrightarrow\quad
\Pr\{\exists k:\ p_{(k)}\le 0.05\,k/m\}<0.04799943 .
$$

This is an upper bound. The general conjecture remains open here.\
这里给出误报概率的上界。一般猜想仍未解决。

[310 · Two rank ranges / 两段排名](310-restricted-ranks.md) → [311 · Polar integration / 极坐标积分](311-angular-budget.md) → [312 · Bounds / 上界](312-two-factors.md)
