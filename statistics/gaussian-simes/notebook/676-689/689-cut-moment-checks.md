# 689　支撑间隔的证明路线和有限核验

2026-12-15。解析论证待独立复核。若只看较强的 [688](688-uniform-interior-gap.md)，可按下表阅读。

| 位置 | 用途 |
| --- | --- |
| [650](../650-652/650-one-point-increment.md)、[665](../653-670/665-signed-directions.md)、[667](../653-670/667-square-difference.md)、[668](../653-670/668-three-intervals.md) | 从可能的有限严格反例选出最小元，给出允许的二阶扰动及其双时刻公式 |
| [671](../671-675/671-near-unit-tail.md)、[672](../671-675/672-localized-noise.md)、[676](676-linear-noise.md)、[685 第 1 节](685-uniform-origin.md) | 只共享一小部分私有噪声，先固定方向完成变分，再取得对方向一致的较弱幂次 |
| [681](681-interval-kernels.md) 至 [684](684-cancel-first-moment.md) | 右段的一阶矩恒等式，左段带终点距离的矩上界，局部项与平方差项的抵消 |
| [685](685-uniform-origin.md) 至 [687](687-uniform-localization.md) 和 [678](678-narrow-levels.md) | 控制早段、跨区间项和两个等高区间，强制早段贡献达到一定大小 |
| [677](677-offset-interval.md)、[688](688-uniform-interior-gap.md) | 早段贡献限制近邻质量，继而中间时间积分的下界与之矛盾 |

[679](679-early-contribution.md) 和 [680](680-no-strong-contact.md) 是较短的范数收敛情形证明。统一证明只复用其中的条件正态估计，不以该情形结论作为前提。

## 1　有限核验

运行 [audit_cut_moments.py](../checks/audit_cut_moments.py)，输出见 [记录](../results/cut-moment-audit.txt)。程序使用 Python 3 标准库，保留断言。以下次数均按循环实际计数。

* 枚举 6 个给定位置上各取 0 至 3 的整数增量。直接找最小余量的最后逆像，检查 11,200 个切点，其中 3,576 个切点紧接同值，另验 35,128 对距离和 31,572 次加跳判断。检验 [681](681-interval-kernels.md) 中需要的路径关系。
* 将 [684 式 (4)](684-cancel-first-moment.md) 乘 $tr$ 清分母，对整数 $1\le t<r\le35$ 和两个函数值各从 $-6$ 到 6 作 100,555 次精确比较。
* 对 [682 式 (1)](682-right-moment.md) 的一阶矩作 81 次单原子浮点核对。对 [683 第 4 节](683-left-moment.md) 最后的一维积分在 36 组参数上比较上界并核对其积分。两组相对容差分别为 $10^{-9}$ 和 $10^{-11}$。

## 2　单原子核对的独立表达

设区间长度 $h$，只在 $0<p<h$ 有高度 $A$ 的原子。若跳跃大小 $v$ 不到 $p$，则通过，$y=h-v$ 且 $t_s=s+v\mathbf1_{\{s\ge p-v\}}$。将这个 $t_s$ 直接代入 [681 式 (1)](681-interval-kernels.md)，令 $w=\sqrt{s/(y-s)}$，得到固定 $v$ 的积分
$$
 \frac{y j_c(y)}c+
 v\sqrt{\frac2\pi}\frac{e^{-k}}{y^2}
 \left[\frac{e^{-k w_0^2}}{w_0}
 +(1-2k)\frac{\sqrt\pi}{2\sqrt k}\operatorname{erfc}(\sqrt k\,w_0)\right],
 \qquad k=\frac{c^2}{2y},\quad w_0=\sqrt{\frac{p-v}{h-p}} .
$$
其中方括号是 $\int_{w_0}^\infty (1+w^{-2})e^{-k w^2}\,dw$。另一侧在给定 $v$ 下为 $(A+c+h/c-hc/y)j_c(y)$。两式只在对 $0<v<p$ 按到达时间密度 $f_A$ 积分后比较。

用 $v=p\sin^2\theta$ 换元。在单层 4,096 格中点求积时有例子超过预设误差，网格加倍后残差约缩为四分之一。记录中的程序对两侧各自用 2,048 和 4,096 格的中点值作 $(4I_{4096}-I_{2048})/3$ 外推，保持原容差。再以 4,096 和 8,192 格重复比对，81 组最大相对差小于 $10^{-12}$。浮点比较没有给出严格的积分误差证书。

## 3　核验的限制

程序不证明通过路径的连续时间分解、随机极限和参数一致性，也不验证最小元必然存在。它只检查列明的有限关系和数值例子。[688](688-uniform-interior-gap.md) 是有前提的解析推导。此处既没有证明一般双侧高斯 Simes 不等式，也没有得到严格反例。
