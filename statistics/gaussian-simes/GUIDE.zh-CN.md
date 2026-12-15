[English](GUIDE.md)　|　**中文**

# 如何复核早期的小水平界

最新的三项与四项论证见[第二版论文](../../preprints/001-gaussian-simes/low-dimensions/README.zh-CN.md)。本页保留早期变维数结果的复核次序。两轮计数将维数指数推至 $19/20$，可从[第 262 至 267 篇](notebook/262-267/README.zh-CN.md)开始。

## 早期第四版

[原始证明](notebook/250-fourteen-fifteenths.md) · [复算](REPRODUCE.zh-CN.md) · [文献](REFERENCES.zh-CN.md)

设 $a=\Phi^{-1}(1-\alpha/2)$。在联合中心高斯、边际方差为一的模型下，若某非空子集的每个双侧 p 值都不超过 $\alpha$ 乘以该子集总权重，就拒绝，记概率为 $F$。草稿提出存在绝对常数 $\alpha_0,c>0$，当权重之和为一、每项至少为 $\alpha^{14/15}$ 且 $0<\alpha\le\alpha_0$ 时，

$$
\alpha-F\ \ge\ c a^2\alpha^2\sum_{i<j}w_iw_j\rho_{ij}^2\sqrt{1-\rho_{ij}^2}.
$$

等权时对应 $m\le\alpha^{-14/15}$ 的普通 Simes 检验。两个常数都没有显式值。固定水平、任意维数的情况仍未解决。

### 复核次序

1. [第 250 篇](notebook/250-fourteen-fifteenths.md)陈述结果。只假设原系统接近等号。[第 217 篇](notebook/217-standalone.md)和[第 221 篇](notebook/221-group-count.md)给出方向聚类所需的局部估计。[第 232 篇](notebook/232-two-threshold-count.md)用两道门槛控制强相关对的数量。
2. [第 248 篇](notebook/248-two-neighbor-classes.md)补充[三项估计](notebook/233-triple-tilts.md)。在偶次张量幂上用柯西不等式，每个矩和都要保留一个完整的成对余量因子。对数表与角点凹性需要分别核对。
3. [第 249 篇](notebook/249-deficit-split.md)按余量分支。余量大时，先约束支撑再枚举外部坐标。余量小时，用更强的成对计数。三阶情形还要核对[第 236 篇](notebook/236-weak-neighbor-pairs.md)奇次张量估计中的对角项。
4. [第 226 篇](notebook/226-weak-support.md)保留弱相关集合中的有符号项。[第 227 篇](notebook/227-all-groups.md)在同一样本上比较原系统和代表系统。两者都要估计至少一个外部对被激活的概率。最后检查第 250 篇第 3 节的常数。

[核验程序](REPRODUCE.zh-CN.md)覆盖区间界、对数表、弱相关集合的第二套计算和 14 项实代数判定。概率推导和维数一致性仍需人工复核。

## 任意相关符号的早期版本

[第 238 篇](notebook/238-eleven-twelfths.md)在充分小水平下得到指数 $11/12$，早于它的[第三版](notebook/235-nine-tenths.md)给出 $9/10$。

1. [第 236 篇](notebook/236-weak-neighbor-pairs.md)去掉共同投影。原本几乎正交的邻居在残差空间中可能有负内积。奇次张量幂将负项控制在正项与对角项之内。
2. [第 237 篇](notebook/237-shared-neighbors.md)用二坐标投影约束元组数量。注意奇数个位置时的熵不等式，以及固定强边的两种选择各自使用余量的次数。
3. [直接计算](notebook/checks/audit_joint_direct.py)与[区间计算](notebook/checks/audit_eleven_twelfths_bounds.py)使用不同的细分核对同一标量不等式。两者共用解析假设。

## 弱相关情形

[第 229 篇](notebook/229-growing-order.md)按平均相关平方选择截断阶数，[第 230 篇](notebook/230-growing-constants.md)追踪常数。等权时设 $A=\log(1/\alpha)$、$L=\log(m/\alpha)$、$\mu=\max_{i\ne j}|\rho_{ij}|$、$\eta=m^{-2}\sum_{i\ne j}\rho_{ij}^2$。单独的补充稿提出

$$
 A\ge1000,\qquad \mu L\le\frac{A^2}{1000(A+\log L)}
 \quad\Longrightarrow\quad F\le\alpha-\frac{\alpha^2 L\eta}{400}.
$$

此处显式起点只适用于上述相关限制。要核对密度积分的角点扣除，以及有放回抽取时的匹配计数。[有限检查](notebook/checks/audit_growing_order.py)只覆盖整数配置。

## 方向分离时的另一范围

[第 243 篇](notebook/243-separated.md)假设最大与最小权重之比有固定上界 $R$，提出存在常数 $c_R,\alpha_0(R)>0$，使得

$$
\alpha-F\ge c_R a^2\alpha^2\sum_{i<j}w_iw_j\rho_{ij}^2
$$

对 $0<\alpha<\alpha_0(R)$、$m\le\alpha^{-21/20}$、各不同方向对均满足 $\sqrt{1-\rho_{ij}^2}\ge\alpha^{1/500}$ 的情形成立。允许奇异分布和正负相关混合。方向过于接近时可能不满足分离条件。

1. [第 239 篇](notebook/239-triple-obstruction.md)构造一个对全部水平满足 Simes 界的块模型。在指数达到 $2\sqrt2/3$ 时，原始三项和与成对余量之比仍会发散。
2. [第 240 篇](notebook/240-local-row-count.md)使用每个坐标的局部份额。需复核高斯质量转移到窄带的步骤及邻居对的两种计数。
3. [第 241 篇](notebook/241-star-decomposition.md)按最大成功集分解余项。[第 242 篇](notebook/242-star-errors.md)估计同时含强边与被局部规则排除的边的三元组，两条边可能重合。
4. 第 243 篇先估计绝对误差。对趋于等号的假设序列，据此限制强边数量，再次应用三项估计。

### 方向分组时

[第 246 篇](notebook/246-group-range.md)在余量中恢复 $\sigma_{ij}=\sqrt{1-\rho_{ij}^2}$。要求 $w_i\ge\alpha^2$，可分为至多 $\alpha^{-21/20}$ 组，组总权重之比有固定上界 $R$，组内 $\sigma_{ij}\le a^{-8}$，组间 $\sigma_{ij}\ge\alpha^{1/500}$，水平充分小。

[第 244 篇](notebook/244-cluster-shares.md)在局部计算中保留全体组员。[第 245 篇](notebook/245-cluster-weak.md)在小的弱相关组集上比较原系统与代表系统。除受控例外外，最大成功集所触及各组的总权重至多是该成功集权重的两倍。第 246 篇第 4 节处理组内偏差极小、组间无强边的情形。

[第 247 篇](notebook/247-necessary-concentration.md)给出等权、$m\le\alpha^{-21/20}$、水平充分小时出现反例的必要条件。某一坐标的 $\sigma_{ij}\le\alpha^{1/1000}$ 邻域内必须有超过 $\alpha^{-\epsilon}$ 个坐标，计入自身及所有重复方向，其中绝对常数 $\epsilon>0$ 未显式给出。
