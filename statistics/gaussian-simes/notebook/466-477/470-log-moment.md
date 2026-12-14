# 470　递推中的指数和对数矩

2026-12-14。解析证明草稿，待独立复核。目标是从 [469 式 (2)](469-marked-records.md) 去掉 $L$ 和 $S_0$。常数只依赖固定的 $A,p$。噪声参数 $0<\tau\le1/2$ 可以任意小。

## 1　选择一列指数

对整数 $k\ge0$ 令
$$
 \epsilon_k=2^{-8-k},\quad \eta_k=1-\epsilon_k,\qquad
 \gamma_0=1/16,\quad \lambda_k=(1+\epsilon_k)\gamma_k,\quad
 \gamma_{k+1}=(1+10\epsilon_k)\gamma_k .
$$
则 $1/16\le\gamma_k<\lambda_k<\gamma_{k+1}<1/8$，因为 $\sum_k10\epsilon_k=10/128<\log 2$。记 $\epsilon=\epsilon_k$，有
$$
 (1+10\epsilon)(1-2\epsilon/1000)(1-\epsilon)^4
 \ge (1+10\epsilon)(1-5\epsilon)\ge 1+\epsilon .
$$
所以 [468 式 (1)](468-marked-slope.md) 的条件对 $\lambda=\lambda_k,\ \nu=\gamma_{k+1}$ 成立，下一步的平滑参数恰好是 $\eta_{k+1}$。固定 $S_0$，写 $\mathcal L_k=\mathcal L(\eta_k,\gamma_k;S_0)$。

## 2　取消乘数截断

令 $\Delta=\lambda_k-\gamma_k\ge\epsilon_k/16$。对每个 $m\ge1$，
$$
 m^{\gamma_k}\le\sum_{q=1}^\infty e^{-\Delta(q-1)}
     \min\{e^q,m^{\lambda_k}\}.
$$
只用 $q-1\le\log m\le q$ 的那一项就足够，因为 $\lambda_k<1$。同一不等式在取条件期望、乘非负得分、求和并取最大值之后仍给出上界。因此 $U_{\eta_k,\gamma_k,\infty}>u$ 时，至少有一个整数 $q\ge1$ 使
$$
 U_{\eta_k,\lambda_k,e^q}>u(1-e^{-\Delta/2})\,e^{\Delta(q-1)/2}.
$$
否则代回上式，几何级数总和至多为 $u$。

当右侧不小于 1 时，可对每一项使用 469 式 (2)。于是对 $u\ge C/\epsilon_k$，
$$
 \Pr(U_{\eta_k,\gamma_k,\infty}>u)
 \le \frac{C\epsilon_k^{-C}\beta}{\tau u}(1+\mathcal L_{k+1}) .\tag{1}
$$
这里用 $1-e^{-\Delta/2}\ge\Delta/4$ 和 $\sum_{q\ge1}(1+q)e^{-\Delta(q-1)/2}\le C/\Delta^2$。对任意输入都使用同一个 $\mathcal L_{k+1}$ 上界。

## 3　递推不会随门槛位置增大

由 (1) 并用 $\beta\le1$，对 $\log(1+U)$ 的尾界积分，得到
$$
 \mathcal L_k\le C\left(1+k+\log(1/\tau)+\log(1+\mathcal L_{k+1})\right).
$$
具体地，若 $P(X>u)\le B/u$ 在 $u\ge u_0\ge1$ 成立，则
$\Pr(\log(1+X)>\log(2+2B+2u_0)+x)\le e^{-x}$ 对 $x\ge0$ 成立。取二阶矩即可。

记 $J=\sup_{k\ge0}\mathcal L_k/(k+1)$。对于固定 $S_0$，由 469 式 (1) 后的粗界及 $\log C_{\eta_k}=O(k+1)$，先验有 $J<\infty$。代入 $\mathcal L_{k+1}\le(k+2)J$，再取上确界，
$$
 J\le C(1+\log(1/\tau)+\log(1+J)).
$$
用 $\log(1+J)\le J/(2C)+C'$ 得 $J\le C''(1+\log(1/\tau))$，独立于 $S_0$。这是对所有有限输入的统一估计，没有假定无穷递推的尾项消失。

## 4　可用的概率界

取 $k=0$，记 $\eta_0=255/256,\ \gamma_0=1/16$。现在允许任意 $s\ge1$。存在固定 $u_0,C$，使
$$
 \boxed{\quad
 \Pr\left(\max_{z\in\mathcal Z}\sum_i w_i f_{\eta_0,z}(\langle a_i,Y\rangle)
       \mathbb E_B m_{\eta_0}(P_iY)^{\gamma_0}>u\right)
 \le \frac{C\beta}{\tau u}\big(1+\log(1/\tau)\big)
 \quad(u\ge u_0).
 \quad}\tag{2}
$$
门槛集可以很大，右边不依赖它的大小。系数 $\tau^{-1}$ 本身在零附近不可积。下一篇把 (2) 与不含 $\tau$ 的未乘权尾界相交，只在对数中付出 $\tau$ 的代价。
