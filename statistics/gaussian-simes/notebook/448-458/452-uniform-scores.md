# 452　同一段内后续项的软门槛得分

2026-12-14。解析推导，待独立复核。沿用 [450](450-simultaneous-pairs.md) 和 [451](451-relative-kernel.md)，令 $\eta=P^{-1/4}$。在 $[a,e_0]$ 中作等分，间距至多 $1/P$、点数至多 $2+P(e_0-a)$，包含两端。记 $S_R(t)=\sum_{j\in R}Q_j(t)$。

## 1　一个区间的好事件

存在只由高斯输入决定的偶事件 $\Omega_a$，在其上 450 式 (1) 至 (3) 成立，且在所有本段网格点有
$$
 \boxed{\quad S_R(t)\le (1+C\eta) C_{R,a}+C\eta .\quad}\tag{1}
$$
对标准高斯输入有 $\Pr(\Omega_a^c)\le C a^{-4}$。本篇只作一个时间段的估计。各个 $a$ 的 $\Omega_a$ 可以不同。

取 $U=U_R(t)$ 为 451 的单向平滑。由 450 第 2 节及 [391 第 1 节](../390-397/391-log-gradient.md)，
$$
 S_R(t)\le\sum_{j\in R} q_j'\le U,\qquad
 q_j'=w_j e^t\exp(-(t-W_j)_+/\eta).
$$
置 $f_t=\log(1+U)$，$D_t=\|\nabla f_t\|^2/R(z(t))^2$。几乎处处有
$$
 \eta^2 D_t\le \frac{\sum_{i,j\in R} q_i'q_j' r_{ij}}{(1+U)^2}\le1 .
$$
对 450 式 (3) 在单向平滑中积分，得到在该篇好事件上
$$
 \left\|\sum_{j\in R}q_j' a_j a_j^\top\right\|_{\rm F}
 \le \rho U+C a^{-15p}.
$$
确实 $q_j'$ 不大于 $U$ 的对应单项，故可以按半正定序比较再用范数三角不等式。低于 $a/2$ 的积分用 $H_R(s)\le e^{a/2}$ 和 $v\ge a/(2\eta)$。由 Cauchy 不等式，前述含 $r_{ij}$ 的分子不超过该范数乘 $\sum q_j'$。计入失败概率得
$$
 \mathbb E D_t^p\le C\eta^{-2p}(\rho^p+a^{-10p}).
$$

## 2　高斯旋转

同 [392 式 (3)](../390-397/392-rotation.md)，沿 $Y\cos u+Y'\sin u$ 旋转至 $u=\arccos b_t$，用该向量与其速度独立和两次 Jensen 不等式，得
$$
 \Pr\{f_t>\log(1+P_{b_t}U)+\eta\}
 \le C \eta^{-2p}L^p\mathbb E D_t^p .
$$
这里 $\sigma_t^2 R(z(t))^2\le CL$。因为 $L\rho=a^{-\gamma/4}$，$\eta^{-4}=P\le a^{\gamma/100}$，$p\ge30/\gamma$，故右侧至多 $C a^{-7}$。所有网格点至多 $C a^2$ 个，取并集并加上 450 的失败事件，总概率至多 $C a^{-4}$。其补集即为 $\Omega_a$。

在这个事件上，$S_R(t)\le e^\eta P_{b_t}U+e^\eta-1$，且 $\mathcal M\le a^{12p}$。用 451 式 (2) 取 $D=20p$，并用 $a^{-\gamma/8}\le \eta$ 和 $B_{R,a}\le C_{R,a}$，得 (1)。

## 3　为什么保留每一段自己的失败事件

若 $D_0$ 为任意固定可测集，且在 $D_0$ 上 $C_{J,a}<k$，则
$$
 \mathbb E[\mathbf1_{D_0}\mathbf1_{\Omega_a^c} B_{J,a}]
 \le k\Pr(\Omega_a^c)\le C k a^{-4} .\tag{2}
$$
下一篇中移动一个投影会改变高斯分布。按 $w_i$ 对 $i\in J$ 求和后，新分布相对于标准高斯的密度正好由 $B_{J,a}$ 给出，适用于偶函数。用 (2) 即可支付这一段的例外。若将全部段的共同好事件用于移动后的样本，会在求和时多出段数。
