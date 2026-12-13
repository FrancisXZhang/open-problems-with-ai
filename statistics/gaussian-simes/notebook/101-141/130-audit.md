# 130　有界条件数结论的复核路线

> 后续草稿将结论推至少量分散的奇异方向，见 [137](137-weaker-projection.md)。另一条路线和复核范围见 [141](141-reading-guide.md)。

2026-12-13。研究中的证明草稿。现阶段没有一般证明或经过认证的反例。下列交叉核对来自同一研究过程。尚未独立审查或形式验证，未判定文献首创性。

## 先辨认覆盖范围

[129 的命题和合并证明](129-bounded-spectrum.md) 讨论等权、双侧、全局零假设下的高斯检验。设 $F_R(\alpha)$ 是至少有一次越线的概率。给定有限常数 $H>1$，草稿的结论为
$$
\exists M_H<\infty,\ c_H>0,\quad
\forall m\ge M_H,\quad\forall R\text{ 为正定相关阵且 }\lambda_{\max}(R)/\lambda_{\min}(R)\le H,
\quad\forall\alpha\in(0,1),
$$
$$
\alpha-F_R(\alpha)\ \ge\
c_H\left(\frac1m\sum_{i<j}R_{ij}^2\right)
\frac{\alpha^2(1-\alpha)}{1+m(1-\alpha)^2}.
$$

直观地说，先限制整体线性依赖的强度，再让检验数充分大。每项可以和其余每一项都有相关，符号任意。结论对每个达到门槛的有限项数都是精确不等式，允许水平随项数任意变化。尚未给出实际门槛。要解决一般问题仍须处理门槛以下的项数，也须处理条件数无界和奇异情形。把一个给定小矩阵与许多独立检验拼接会改变门槛和排名，不能据此倒推原矩阵的结论。

## 可以从哪里开始反查

记 $\delta=1-\alpha,\ t=\alpha/m,\ w=t/\delta^2,\ \mu=m^{-1}\sum_{i<j}R_{ij}^2$。关键是独立时接受概率为 $\delta$，一般模型对它的增量等于 $\alpha-F_R$。

1. **二元项的符号。** 读 [105](105-independent-pair.md) 的两个外部排名分布和 [107 式 (1)](107-spectrum-audit.md) 的直接证明。只有一对相关时，增量由条件尾概率的单调性决定。对所有对加和记为 $D_2$。在 $w\to0$ 处要用 [116](116-many-positions.md) 对不同相关系数给出的不同幂次。只用 $\mu$ 的粗下界不能压住大相关的三元项。
2. **当 $m\delta^2$ 有界且 $\mu$ 有正极限。** [119](119-conditional-spectrum.md) 先保留独立噪声，证明条件接受概率除以 $\delta$ 有分布极限。用非负性只向下给出期望界。[120](120-real-mixture.md) 先把极限中的实函数作网格平均，在球内用高斯分部积分，利用 [111](111-binned-score.md) 的二元积分核凹性取得正余量。顺序是先固定网格和球，令项数趋于无穷，再放大球，最后细化网格。这里不要求大方差高斯变量有相应的二次指数矩。
3. **当 $m\delta^2$ 有界且 $\mu\to0$。** 仅有分布极限可能看不见远小于 $\delta$ 的差值。[121](121-sparse-conditioning.md) 选择迹至多 $C m\mu$ 的公共部分。[122](122-conditional-coefficients.md) 在给定公共部分后估计条件 Hermite 系数。[123](123-bounded-critical.md) 对异常事件先放弃非负的原接受概率，再补回有限次数项，保留 $\delta\mu$ 尺度的严格下界。
4. **当 $w\to0$ 且谱偏差至多 $1/2$。** [115](115-local-projection.md) 在接受事件上分别控制每个坐标的投影。[116](116-many-positions.md) 控制大支撑，[117](117-cluster-projection.md) 以相关图对固定支撑求和。只需 [118](118-spectral-all-levels.md) 式 (2) 和第 3 节的粗二元下界。一般结论可直接用 123 处理另一段，因而不必依赖 110 的极限比较。
5. **当 $w\to0$ 且谱偏差超过 $1/2$。** 此时 $\mu\ge 1/(8m)$。[124](124-physical-projection.md) 直接估计固定支撑的密度，对带负幂的区间保留 $t$ 而非提前改用 $w$。[125](125-two-small-regimes.md) 处理 $\mu$ 或 $\alpha$ 极小的两类参数。其余参数下，[126](126-exceptional-rows.md) 按潜在向量选出异常行，[127](127-fixed-outsiders.md) 对任意固定异常取值估计普通位置的投影，[128](128-truncate-support.md) 最后才将普通位置数换回全部位置数。好事件之外，补回的是一个预先固定截点以下的全部项之和。该截点须在选好异常行数上界之后确定。

独立基准和规范化分别见 [104 第 2 节](104-ballot-projection.md)、[103](103-symmetric-hermite.md)。共同的估计见 [91 第 2 节](../051-100/91-count-explicit.md) 的高斯乘积界、[108](108-poisson-ballot.md) 的两端计数和 [109](109-separated-coefficients.md) 的分部积分。

## 本次复核实际改动

- 107 第 2 节和 109 式 (3) 的旧推算低估了重复命中同一邻居的因子。$\|g\|_2\le\sqrt{2k/m}$ 与 $\|F''\|_2\le 2d/\sqrt m$ 的乘积直接给出 $Cd^{3/2}/m$。原稿的 $Cd/m$ 没有由这两个界推出。已经修正两处，并将 109 中后续的 $Cd^{5/2}\nu^2$ 放宽为 $Cd^3\nu^2$。最终的 $\exp(C\sqrt d\log(2+d))$ 可以吸收这些多项式因子，后续按次数求和时的几何衰减不变。
- 129 先应用 123，再在 $w\to0$ 时应用 118 的小 $w$ 估计，写清楚了依赖关系。124 至 128 在总谱偏差较大时都没有假定原始高斯联合密度比平方可积。

## 有限核对

在仓库根目录执行以下命令。最后一项用 SymPy，其余三项用 Python 标准库。脚本使用断言，执行时保留 Python 默认的断言检查。

~~~sh
cd statistics/gaussian-simes/notebook/checks
python3 guard.py -- python3 audit_symmetric.py
python3 guard.py -- python3 audit_score.py
python3 guard.py -- python3 audit_transition.py
python3 guard.py -- python3 audit_conditional.py
~~~

| 内容 | 有限范围与输出 |
|---|---|
| [对称化](../checks/audit_symmetric.py) | [圆周起点 12,012 次、外部网格 59,279 个、Wick 恒等式 5,663 个](../results/symmetric-checks.txt) |
| [有符号密度积分](../checks/audit_score.py) | [单调与振荡各 18 例，含负密度项](../results/score-checks.txt) |
| [固定支撑与图](../checks/audit_transition.py) | [12 组投影比较共 50,406 个有标签单元、6,891 个多重图求和、4,040 个有理指数检查](../results/transition-checks.txt) |
| [条件展开](../checks/audit_conditional.py) | [4 组精确谱分解、11,466 个球面矩关系、15 组非相同多项式求导、30 个按支撑重组的离散模型](../results/conditional-checks.txt) |

最后一项以有理正交矩阵构造谱，比较逐行投影与一次 Schur 补。球面部分验证单项式的角向递推。多项式部分从 Wick 收缩直接求导，再同两种分部积分的结果比较。离散模型在至多 6 个标签上枚举接受单元，核对先区分异常标签和直接按全支撑展开所得的每个系数。**这些都是有限代数检查，无法检验一致极限、异常集概率、无穷级数尾界或所有参数上的符号。**

## 与已有工作的关系

[Wei 的定理 S5.2](https://arxiv.org/pdf/2611.40273#page=32) 给出固定维数下独立点附近的全水平结论，Frobenius 范数半径可依赖维数。[Zhang 的预印本](https://arxiv.org/abs/2611.02513) 包含固定检验数的充分小水平结果，以及每项相关邻居数有界、独立块大小受限等情形下对任意预先固定 $a<1$ 和充分大项数的 $0<\alpha\le a$ 结果。这里对照的是假设和量词，不能据此判断本地草稿是否首次得到某个结论。
