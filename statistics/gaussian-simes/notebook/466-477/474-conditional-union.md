# 474　接近并集上界时必须满足的条件

2026-12-14。解析证明草稿，待独立复核。强化 [466](466-rare-union.md) 的并集不等式。保留一部分高斯信息后，若各组的条件概率之和在一批样本上明显偏低，可以得到固定的严格余量。

## 1　保留一个含噪观测

沿用 466 中 $A,c,C,\beta_j,\mu,s_j,l_j,E_j$ 的定义，$\mu\to0$。对原始输入 $Y$，取
$$
 U=\rho Y+\sqrt{1-\rho^2}\,G,\qquad 0\le\rho<1 ,
$$
其中 $\rho$ 固定，$G$ 为独立标准高斯。可以只观察 $U$ 的某个函数，记所观察到的信息为 $\mathcal F$。取任意固定 $0<\epsilon<1/2$，扩大各组的事件为
$$
 E_j^+(\epsilon)=
 \left\{\sup_{z\ge s_j/2}H_j(z)\ge(1-\epsilon)l_j\right\},
 \quad
 \Lambda_\epsilon=\sum_j\Pr(E_j^+(\epsilon)\mid\mathcal F),
 \quad B=\sum_j\beta_j/l_j .
$$
则
$$
 \boxed{\quad
 \Pr\left(\bigcup_j E_j\right)\le 1-\mathbb E e^{-\Lambda_\epsilon}+o(1),
 \qquad
 \mathbb E\Lambda_\epsilon\le B/(1-\epsilon)+o(1).
 \quad}\tag{1}
$$
这里 $\mathcal F$ 和底层维数都可随系统变化。第二个不等式直接用 [477 第 4 节](477-many-simes.md) 的单组推论或 [200 式 (1)](../182-216/200-constants.md)，将每组权重归一化后用水平 $\beta_j/((1-\epsilon)l_j)$。

[476 第 3 节](476-single-window.md) 将扩大事件的区间缩至 $[s_j/2,2A s_j]$，同时给出只使用单段概率界的证明。因此第 3 节的严格判据也可以用于这个较小事件。

## 2　保留条件期望的证明

在 [472 第 2 节](472-union-bound.md) 的加噪系统里取 $b=1-\tau>\rho^2$。对共同变量 $Y$ 另作观测 $U'=(\rho/\sqrt b)Y+\sqrt{1-\rho^2/b}\,G$。每个 $(Y_j(b),U')$ 的联合分布都与 $(Y,U)$ 相同。给定共同变量和观测噪声，组间仍条件独立。故把 472 第 2 节的 Jensen 步骤改为只对 $U'$ 的相应观测作条件期望，得到
$$
 P(1-\tau)\ge
 \mathbb E\exp\left(-\sum_j\mathbb E[1-D_j(Y)\mid\mathcal F]\right)-o(1).
$$
二阶误差仍由 472 的非条件估计控制。

取固定的 $\eta,\xi\in(0,1/2)$ 足够小，使得 $C_\eta(1-\epsilon)<(1-\xi)(1-\epsilon/2)$，$d_j=(1-\xi)l_j$。在 $E_j^+(\epsilon)$ 的补集上，每个 $z\in[s_j,A s_j]$ 的放大得分中，绝对投影至少为 $s_j/2$ 的部分至多为 $C_\eta(1-\epsilon)l_j$。事实上仅保留这些投影后，全段原始最大值由 $z\ge s_j/2$ 的最大值控制，可用 [467 式 (1)](467-residual-scores.md)。对其余投影用 $f_{\eta,z}(x)\le C$ 在 $|x|\le z/2$ 成立，贡献至多 $C\beta_j$。因此 $\mu$ 充分小时 $S_{j,\eta}\le d_j(1-\epsilon/2)$。

由 467 式 (1) 及 306 式 (4) 的尾界，$\Pr(S_{j,\eta}/d_j>u)\le C'\beta_j/u$，$C'$ 不依赖 $p$。于是
$$
 \sum_j \mathbb E[(1-D_j)\mathbf1_{(E_j^+(\epsilon))^c}]
 \le C'\int_0^{1-\epsilon/2}p u^{p-2}\,du
 =C'\frac{p}{p-1}(1-\epsilon/2)^{p-1}.
$$
利用 $e^{-x}$ 在非负轴为 1-Lipschitz 函数，条件期望的和可用 $\Lambda_\epsilon$ 替换，损失不超过上式。再用 471 的比较和 472 中的成功事件界，先令 $\mu\to0$，再令 $\tau\downarrow0$，最后令 $p\to\infty$，得到 (1)。$\eta,\xi$ 只需固定在上述范围内。

## 3　一个充分的严格判据

若存在固定 $a>0$、$\delta>0$、$\epsilon_0>0$ 和事件 $K\in\mathcal F$，使得对充分靠后的系统
$$
 \Pr(K)\ge a,\qquad
 \sum_j\Pr(K,E_j^+(\epsilon_0))\le \Pr(K) B-\delta ,\tag{2}
$$
则存在固定 $\delta'>0$ 使
$$
 \Pr\left(\bigcup_j E_j\right)\le1-e^{-B}-\delta'
$$
最终成立。证明中先取 $\epsilon\le\epsilon_0$，故 (2) 也适用于 $E_j^+(\epsilon)$。对 $x\ge0$，
$$
 e^{-x}\ge e^{-B}\{1-(x-B)+\tfrac12(B-x)_+^2\},
$$
由指数函数的切线及正半轴二阶展开得到。由于 $\mathbb E[\mathbf1_K(B-\Lambda_\epsilon)]\ge\delta$，柯西不等式给 $\mathbb E(B-\Lambda_\epsilon)_+^2\ge\delta^2$。因此
$$
 \mathbb E e^{-\Lambda_\epsilon}
 \ge e^{-B}\{1-B\epsilon/(1-\epsilon)+\delta^2/2-o(1)\}.
$$
$B\le1/c$，取足够小的固定 $\epsilon$，可取 $\delta'=e^{-1/c}\delta^2/8$。这证明了严格判据。

特别地，若 $\Pr(\bigcup E_j)=1-e^{-B}+o(1)$，则对任意上述观测和任意固定 $\epsilon>0$ 足够小，$\mathbb E(B-\Lambda_\epsilon)_+^2\le 2B\epsilon/(1-\epsilon)+o(1)$。这是逼近上界的必要条件，不要求各组的条件概率单独接近常数。
