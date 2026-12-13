# 319–324 · Correlation and significance levels / 相关性与显著性水平

[Main result / 主要结论](324-both-limits.md) · [Convex sets / 凸集比较](323-convex-mixing.md) · [Checks / 复算](../../REPRODUCE.md)

**Partial results, pending review / 局部草稿，待独立复核**

For equal weights, Simes rejects when $p_{\rm S}=\min_k m p_{(k)}/k\le\alpha$. At each covered level the draft bounds $\Pr(p_{\rm S}\le\alpha)$ by $\alpha$ under the global null. The rule at 5% stays the same.\
等权时，把所有检验合成一个数 $p_{\rm S}$。例如，若 8% 也在覆盖区间内，所有原假设都成立时，得到 $p_{\rm S}\le0.08$ 的概率至多为 8%。只核对 5% 不能推出这一点。

| Model / 模型 | Levels / 水平 | Limits / 限制 |
| --- | --- | --- |
| [Growing groups / 组数增长](324-both-limits.md) | $0<\alpha\le1-1/\log g$ | Within-group correlations approach one. 组内相关趋近 1，组数 $g$ 的起点未知。 |
| [Fixed example / 固定算例](324-both-limits.md) | 5%–99% | Correlation 0.81 across pairs in each group. 同组不同对的相关为 0.81，共 $2\times10^{24024}$ 个检验。 |
| [Smaller example / 较小算例](322-near-copies.md) | 5%–25% | Same correlation across pairs. 同组不同对也为 0.81，共 $2\times10^{8712}$ 个检验。 |

The models are singular and require specific bounds on the common factors and residuals. The growing family eventually covers each fixed level below one. Its cutoff depends on that level. The general conjecture remains open here.\
这些奇异模型对共同因素和残差都有约束。每个固定水平最终都能覆盖，所需组数随水平变化。一般猜想仍未解决。

[319 · Slices / 截面](319-thin-noise.md) → [320 · Thresholds / 门槛](320-close-times.md) → [321 · Ranks / 排名](321-dispersed.md) → [322 · Groups / 分组](322-near-copies.md) → [323 · Convexity / 凸性](323-convex-mixing.md) → [324 · Limits / 极限](324-both-limits.md)
