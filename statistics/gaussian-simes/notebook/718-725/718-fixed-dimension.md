# 718　固定高斯维数时，无需修正目标也能得到有限支撑

2026-12-15。解析证明草稿待独立复核。本篇不假设一般猜想存在反例。与 [711](../705-717/711-line-reward.md) 至 [713](../705-717/713-weight-curvature.md) 的好处不同，这里先固定任意有限 $r$，且方向均在 $\mathbb R^r$ 的**单位球面**上，不另加私有噪声。

## 1　定理

令 $A,c>0$，$\mu$ 为球面概率测度，$Q=\Psi(A,c;\nu_\mu)$ 如 [622](../615-629/622-critical-minimum.md)。只假设对每个有界可测实函数 $f$，$\int f\,d\mu=0$，在充分小的正负 $h$ 上有
$$
 \Psi(A,c;\nu_{(1+hf)\mu})\ \ge\ Q. \tag{1}
$$
则 $\mu$ 仅支撑在有限条直线上。此处不要求沿球面移动方向时也达到最小，更不要求能往更高维的方向加质量。

定量地，设 $A,c$ 在一固定紧正矩形内，且在支撑上
$e_\mu(u)=\int\langle u,w\rangle^2\,d\mu(w)\ge\lambda>0$。则存在仅依赖矩形和 $\lambda$ 的常数 $b>0$，使任意两条不同的支撑直线满足
$$
 \boxed{\quad \sigma=\sqrt{1-\langle u,v\rangle^2}
 \ \ge\ \frac{b}{r^{3/2}(1+\log r)^2} .\quad} \tag{2}
$$
对单个模型总有某个 $\lambda>0$，因为支撑紧、$e_\mu$ 连续，且每个支撑点附近都有正质量。定性结论由 (2) 和球面紧性得到。定量的方向数上界为 $(1+2/b_r)^r$，其中 $b_r$ 是 (2) 右边。选单位代表后，欧氏距离至少为 $\sigma$，比较不交开球与半径 $1+b_r/2$ 的球的体积即可。

## 2　检查此前各步所需的最小性

下面可将 [709](../705-717/709-many-lines.md) 的有限维推论直接应用到本篇。为指明依赖关系，列出使该论证适用于 (1) 的理由。

* [665 第 2 节](../653-670/665-signed-directions.md) 的二次型非负只需 (1)。[664](../653-670/664-distributed-variation.md) 的可积性由 $e_\mu\ge\lambda$ 和 [655 第 1 节](../653-670/655-gaussian-boundary.md) 给出。这里没有使用权重平均值以外的斜率条件。
* [669](../653-670/669-variance-inequality.md) 和 [690 第 1 节](../690-698/690-spherical-transfer.md) 从这个二次型得到两个支撑点的平方差不等式。局部化只需各自邻域有正质量，允许依赖所选点。用到的 [671](../671-675/671-near-unit-tail.md) 的高次早段控制也只在此处逐点使用。[690 第 2、3 节](../690-698/690-spherical-transfer.md) 和 [685](../676-689/685-uniform-origin.md) 的一致常数只需共同的相关下界和紧正参数。
* [691](../690-698/691-close-unit-pair.md) 中的下界、样本选择和正态尾估计，从这里起均不再用新的变分方向。[694](../690-698/694-spherical-samples.md)、[695](../690-698/695-small-endpoint.md)、[696](../690-698/696-moving-radius.md)、[705](../705-717/705-close-cut.md) 和 [706](../705-717/706-partial-scaling.md) 至 [708](../705-717/708-subspace-obstruction.md) 只在上述条件下抽取或变换高斯样本。[688](../676-689/688-uniform-interior-gap.md) 用于排除内部质量的那一步在本篇没有必要，因为 $\mu$ 全在球面上。所有截断起点和常数可以按前述矩形和 $\lambda$ 统一选择。

记 $I=I(u,v)$ 如 [690](../690-698/690-spherical-transfer.md)，$d=-\log I$。若 $\sigma$ 足够小，[691 式 (1)](../690-698/691-close-unit-pair.md) 给出 $d$ 足够大，且
$$
 1/\sigma\le C d^{3/2}\sqrt{\log d}.
$$
若 $r\le\alpha d/\log d$，把全部 $\mathbb R^r$ 作为 [708 式 (1)](../705-717/708-subspace-obstruction.md) 的 $E$，其中残差恒为零，矛盾。故 $d\le C' r(1+\log r)$，这是因 $x/\log x$ 在 $x>e$ 严增，可代入足够大的常数倍 $r(1+\log r)$ 比较。代回得到 (2)。若 $\sigma$ 没有充分小，减小 $b$ 即可。

## 3　固定维数时的直接缩放证明

这一节仅用到 [694](../690-698/694-spherical-samples.md) 为止的估计，独立于第 2 节中从 [695](../690-698/695-small-endpoint.md) 开始的子空间构造。仍取 $\sigma$ 小、$d$ 大，反设 $r\le\alpha d/\log d$，其中 $\alpha\le1$ 后定。由 [694 第 2、3 节](../690-698/694-spherical-samples.md) 取得一份高斯输入 $Y$ 和切点 $t$，两个 p 值按 $p\le t<q$ 排列，使
$$
 t\ge d^{-12},\quad q-t\ge c_0t^2,\quad
 B+B_t^+\le C\sqrt d,\quad |X|\le C\sqrt{\log d},\quad
 |W|\le C\sqrt d,\quad \|Y\|\le C'\sqrt d.
$$
最后一项用 $\mathbb E e^{\|Y\|^2/4}=2^{r/2}$ 和概率至少 $e^{-C_0 d}$ 取得。由 [691](../690-698/691-close-unit-pair.md)，$\sigma\le C/d$。故两投影差至多 $C/\sqrt d$，比较正态尾对数得
$q-p\le C p\sqrt{(\log d)/d}$，进而 $t\le C\sqrt{(\log d)/d}$。写 $z=G^{-1}(t)$，$G=2\bar\Phi$，于是 $z$ 与 $\sqrt{\log d}$ 同阶。取
$$
 \ell=(z-G^{-1}(q))/z,\qquad \ell\ge c_1 d^{-25},\qquad \ell=o(1).
$$
下界用 $G$ 的 Lipschitz 界和 $q-t\ge c_0d^{-24}$，上界用两个实际投影的差。

在半径 $d^{-30}$、中心 $Y/z$ 的球内任取输出 $Y'$。令 $U$ 独立均匀于 $[1/4,1/2]$，取 $t'=G(1-\ell U)$。此时 $t'$ 严格介于两个输出 p 值之间，条件密度至多 $C/\ell$。所有方向的绝对投影与原投影绝对值除以 $z$ 的差至多 $d^{-30}$。

先控制输出的 $L_-=\int (p')^{-1/2}\,d\nu'(p')$。令原位置 $p_w=G(|\langle w,Y\rangle|)$，由 $B\le C\sqrt d$ 有 $\nu([0,s])\le\min(1,C\sqrt{ds})$。由 $G(x)^{-1/2}\le C e^{x^2/2}$ 和 $G(x)\le e^{-x^2/2}$，得
$$
 L_-\le C\int p_w^{-2/z^2}\,d\mu(w)\le C' .
$$
最后一步在 $s=1/d$ 处截开，再用分布函数界分部积分，因 $2/z^2=O(1/\log d)$，$d^{2/z^2}$ 有界。

再写 $h_w=1-|\langle w,Y\rangle|/z$，$\delta=d^{-1/8}$。对 $0<v\le 2\delta$，
$$
 \mu\{0<h_w\le v\}
 \le C\sqrt{d\, t\,(\log d)\,v}.
$$
这是因 $G(z(1-v))-t\le C t(\log d)v$，再用 $B_t^+$。设 $L_+(t')$ 为 [677](../676-689/677-offset-interval.md) 的输出右段负半次矩。$h_w\le0$ 没有贡献。对 $0<h_w\le2\ell$，用 $U$ 平均，单个方向至多贡献 $C/\sqrt\ell$。对 $2\ell<h_w\le\delta$，按 $h_w$ 二进分段，单个方向的界为 $C/\sqrt{h_w}$。这是因输出分位数差至少为 $h_w/2$，输出切点分位数在紧区间内。还有 $\ell\le C/\sqrt d$，所以 $2\ell\le\delta$。最后 $h_w>\delta$ 的总贡献至多 $C/\sqrt\delta$。故一致地
$$
 \mathbb E_U L_+(t')\le
 C\big((1+\log d)\sqrt{d\,t\log d}+d^{1/16}\big)=o(\sqrt d).
$$
于是至少一半的切点概率上，两个负半次矩的平方和为 $o(d)$。按 [677 第 3 节](../676-689/677-offset-interval.md) 的密度下界，每份这样的 $Y'$ 都给出区间积分至少 $c_2\ell e^{-o(d)}$。

标准正态落入所用球的概率至少为
$$
 (2\pi)^{-r/2}\,(2d^{-30}/\sqrt r)^r
 \exp[-(\|Y\|/z+d^{-30})^2/2].
$$
取固定 $\alpha$ 充分小，以上概率至少为 $e^{-d/2}$，因为中心长度平方是 $O(d/\log d)$。于是 $e^{-d}=I\ge c_2\ell e^{-d/2-o(d)}$，与 $\ell\ge c_1d^{-25}$ 矛盾。这也给出第 2 节所用的 $r>\alpha d/\log d$。
