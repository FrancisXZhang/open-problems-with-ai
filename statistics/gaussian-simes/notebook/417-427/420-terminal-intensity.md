# 420　末段的强度与小值概率

2026-12-14。解析推导，待独立复核。沿用 [419](419-prefix-rotation.md) 的前段 $E$、剩余区域 $D$、参数及 $Y,Z$。令 $z_0=z(T)$，对 $s=\pm1$ 写
$$
 g_i^s=\sigma^{-1}\exp\left(\frac{z_0^2}{2}
          -\frac{(s z_0-bY_i)^2}{2\sigma^2}\right),\qquad
 l_{is}=\frac{g_i^s}{2m},\qquad
 \Lambda^0_I=\sum_{i\in I,s}l_{is},\qquad \Lambda^0=\Lambda^0_{[m]}.
$$
$g_i^s$ 是 $Z_i$ 在 $s z_0$ 处的条件密度与边际密度之比，故 $\mathbb E\Lambda^0_I=|I|/m$。

## 1　计数的二阶误差

对 $U=Y$ 或 $Z$，$V\le t\le T$，有
$$
 \mathbb E(\Lambda^0)^2\le C,\qquad
 \mathbb E|H_t(U)-\Lambda^0|^2
 \le C\big(\gamma_T+e^{-2(T-t)/3}\big),\quad W\gamma_T\to0 .
 \tag{1}
$$
展开平方后，每个有序对只需比较三个核。第一项为 [418](418-pair-band.md) 的 $K_t(r)$。交叉项取一个尾门槛 $t$ 和一个密度门槛 $T$，其相关绝对值分别为 $br$ 或 $b^2r$。最后一项取两个密度门槛 $T$ 和相关 $b^2r$。确实条件密度乘积可用给定 $Y$ 后独立的残差副本解释，再对 $Y$ 平均。符号相加后是 418 的 $k^*$ 平均。

在 $r\le\epsilon_T=(\log T)^{-1/2}$ 时，三者均可用 418 式 (3) 换成同一项。在 $\epsilon_T<r\le1/2$ 时，三项均由 $C e^{Tf(r)} e^{-c\sqrt{\log T}}$ 控制，因有效相关至少为 $\epsilon_T/2$。在 $r>1/2$ 时，两项含密度的相关至多 $br$，故与 1 的差乘 $T$ 至少为 $\ell/2$，且 $T(f(r)-f(br))\ge\ell/8$。由 418 第 1 节可用 $Ce^{Tf(r)-\ell/8}$。剩下的 $K_t(r)\le C e^{Tf(r)-2(T-t)/3}$。在所有对上取平均，用 $M\le C$，得 (1)，可取
$$
 \gamma_T=(W+\ell+1)\epsilon_T+e^{-c\sqrt{\log T}}+e^{-\ell/8}.
$$
特别地 $\Lambda^0-H_V(Y)\to0$ 于 $L^2$，且 $\Pr(D,\Lambda^0\ge h-\eta)\le C\eta+o(1)$，用 419 第 3 节。

## 2　只需保留有限多个末段排名

设 $A_n=\{\exists k\le n:p_{(k)}(Z)\le k\alpha/m\}$。则
$$
 \lim_{n\to\infty}\limsup_{m\to\infty}
 |F_R(\alpha)-\Pr(E)-\Pr(D\cap A_n)|=0.\tag{2}
$$
确实在 $D$ 中，前段过线概率趋零。若其余过线没有被 $A_n$ 记录，必有一次 $H_t(Z)\ge h$，其中 $V\le t\le T+\log h-\log n$。先取 $n>h_+$ 并固定充分小的 $\eta>0$。从左端点起用步长 $\eta/(4h_+)$，一次过线使左网格点得分至少为 $h-\eta/4$。除去 $\Lambda^0\ge h-\eta$，在某个网格点与强度相差至少 $\eta/2$。用 (1) 和并集界，其概率至多 $C_\eta(W\gamma_T+(h_+/n)^{2/3})$，后一项是几何级数。依次令 $m,n\to\infty$，再令 $\eta\downarrow0$，用 419 式 (2) 及第 3 节即得。

## 3　占固定比例的下标不可能在大块区域上集体消失

对任何固定 $\beta,\xi>0$，存在 $c>0$ 使所有充分大的系统中，任意确定集 $|I|/m\ge\beta$ 都有
$$
 \Pr(\Lambda^0_I\le c)<\xi.\tag{3}
$$
只用均值和二阶矩一般推不出此式。这里利用高斯凸集的性质。

固定整数 $p\ge1$。对每个 $l_{is}^{1/p}$，把其中的 $e^{-v^2/(2p)}$ 在 $v<\sqrt p$ 的部分改为在 $\sqrt p$ 处的切线，其中 $v=(z_0-s bY_i)/\sigma$。在 $[0,\sqrt p]$ 原函数凹，在负半轴切线大于 1，故新函数支配原函数。它非负且凸。取修改后各项的 $\ell^p$ 范数 $V_p$，这是连续凸函数，且
$$
 V_p^p\ge \Lambda^0_I,\qquad \mathbb E(V_p^p-\Lambda^0_I)=o(1).
$$
为证明第二式，按 $g_i^s$ 加权后 $sY_i\sim N(bz_0,\sigma^2)$，故 $v\sim N(a,b^2)$，其中 $a=\sigma z_0\to\infty$。每项的增加量乘 $2m$ 后的期望至多
$$
 C_p e^{-a^2/(2b^2)}
 \int_{-\infty}^{\sqrt p}(1+|v|)^p e^{av/b^2}\,dv=o(1).
$$
这里已用 $1/b^2\ge1$ 丢去一个不超过 1 的二次指数因子，且 $p$ 先固定。

若 (3) 失败，沿子列有 $c_m\downarrow0$ 使左侧至少 $\xi$。任取固定大 $p$，则最终 $\Pr(V_p\le1/2)\ge\xi/2$。由 (1) 和 Cauchy 不等式，$\Pr(\Lambda^0_I\ge\beta/2)\ge c_0>0$。取 $x=(\beta/4)^{1/p}\ge3/4$，得 $\Pr(V_p\le x)\le1-c_0$。由 [Ehrhard–Borell 不等式，定理 1.1](https://arxiv.org/pdf/1709.00061#page=2)，$q(u)=\Phi^{-1}\Pr(V_p\le u)$ 在 $[1/2,2]$ 上凹，且因 $V_p$ 沿一条射线无界而有限。所以
$$
 q(2)\le q(x)+\frac{2-x}{x-1/2}\big(q(x)-q(1/2)\big)\le C_{\beta,\xi}.
$$
这给 $\Pr(V_p>2)$ 一个与 $p$ 无关的正下界。与 $\mathbb E V_p^p\le1+o(1)$ 矛盾，只需先选充分大的 $p$ 再令 $m\to\infty$。
