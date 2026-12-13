# 367　从独立残差换回原系统，误差按检验数的幂次下降

2026-12-13。局部解析证明草稿，待独立复核。相比 [363](363-residual-window.md)，本篇要求更强的残差条件，覆盖 $1\le h\le m$，并将误差降为 $m$ 的负幂。

## 1　条件与结论

用 [362](362-residual-count.md) 的 $R=Q+B$ 及 $\mu_i,s_i,c_{ij},f(r),H,A,z$，这些得分按同一公式定义到所有 $t\ge0$。固定 $0<b<1$，$Q_{ii}\le b^2$，仍记 $T=\log m$。本篇不要求 362 式 (1)，改用
$$
 0<\gamma\le\min\left(\frac14,\frac{1-b^2}{1+b^2}\right),\qquad
 W=m^{-2}\sum_{i\ne j}|B_{ij}|m^{f(c_{ij})}\le m^{-\gamma} .\tag{1}
$$
$\gamma$ 为固定常数。独立残差时 $W=0$。令
$$
 1\le h\le m,\quad J=\lfloor m^{\gamma/8}\rfloor,\quad
 \epsilon=m^{-\gamma/40},\qquad t_J=\log(mh/J).
$$
若 $K$ 为只依赖 $Y$ 的中心对称开凸集，且在 $K$ 上对 $u_0\le t\le t_J$ 都有 $A(t)\le(1-4\epsilon)h$，$0\le u_0\le t_J$，则
$$
 \boxed{\quad h\Pr(K,\exists t\ge u_0:H(t)\ge h)
 \le \mathbb E[\mathbf1_K A(t_J)]+O_{b,\gamma}(\epsilon).\quad}\tag{2}
$$
如果只看 $t\ge t_J$，则不需要对 $A$ 附加任何条件。

## 2　连续变换残差协方差

在保留 $Y$ 的条件下，把残差向量 $(s_i E_i)_i$ 的协方差改为
$$
 B(u)=(1-u)\operatorname{diag}(B_{11},\ldots,B_{mm})+uB,\qquad0\le u\le1 .
$$
设 $D$ 为任意仅依赖 $Y$ 的事件，$L$ 为依赖所有 $Z_i$ 的函数，取值在 $[0,1]$，对每个 $Z_i$ 只通过 $d$ 个绝对值门槛的比较来取值。各坐标的门槛均不小于 $z(t)$，$t\ge0$。在两个端点下，$\mathbb E_u[\mathbf1_D L]$ 的差的绝对值至多
$$
 C_b d^2(1+t)e^{-2t}\sum_{i<j}|B_{ij}| e^{t f(c_{ij})} .\tag{3}
$$

为核对，固定 $Y$，在 $u<1$ 时残差协方差正定。对条件密度 $\phi_u$ 有
$$
 \partial_u\phi_u=\sum_{i<j}B_{ij}\partial_{ij}\phi_u .
$$
直接微分可见，两边除以密度后均为
$\tfrac12(x^\top B(u)^{-1}B'(u)B(u)^{-1}x-\operatorname{tr}(B(u)^{-1}B'(u)))$，$x$ 为减去条件均值的向量。对每一对坐标在各个矩形上积分两次，所得边界系数为四个相邻函数值的交替和，绝对值至多 2。每个坐标有至多 $2d$ 个有符号边界。其余坐标的密度积分后，留下条件二元边界密度。以上在远离 1 的紧区间内可由高斯密度乘多项式控制，也可先给定 $Y$ 积分 $u$ 后取期望。

去掉 $\mathbf1_D$ 再对 $Y$ 积分，得到无条件相关 $\rho(u)=Q_{ij}+uB_{ij}$ 的二元密度。因 $|\rho(u)|\le c_{ij}$，在所需边界的绝对值点上密度至多
$$
 \frac{1}{2\pi\sqrt{1-\rho(u)^2}}\,
 \exp\left(-\frac{z(t)^2}{1+c_{ij}}\right).
$$
又 $1-|\rho(u)|\ge(1-u)(1-b^2)$，故分母的倒数对 $u$ 可积。由 Mills 界，指数项至多 $C(1+t)e^{-2t+t f(c_{ij})}$。合并即得 (3)。趋向 $u=1$ 时把残差实现为两份独立残差的 $\sqrt{1-u},\sqrt u$ 线性组合。各边界的无条件概率为零，故端点期望收敛，允许 $B$ 奇异。若 $L$ 仅依赖一对坐标，则只须保留该对。

## 3　最小的 $J$ 个排名

在 $t\ge t_J$ 时过线与存在一个 $k\le J$ 使 $p_{(k)}\le k/(mh)$ 等价。确实若某门槛要求至少 $mh e^{-t}$ 项，取其向上取整即可，结果至多 $J$。反向取 $t=\log(mh/k)$。

对上述事件用 (3)，取 $D=K,\ d=J,\ t=t_J$。因 $0\le f(c_{ij})\le1$，
$$
 e^{t_J f(c_{ij})}\le h\,m^{f(c_{ij})},\qquad e^{-2t_J}=J^2/(m^2h^2) .
$$
因此概率之差乘 $h$ 后至多 $C_b(1+T)J^4 W=O_b((1+T)m^{-\gamma/2})$。独立残差一端用 [366 式 (3)](366-random-labels.md)，其误差至多 $O_b((1+T)m^{-3\gamma/4})$。这就证明 (2) 的后段版本。

## 4　剩余排名

对 $0\le t\le t_J$，给定 $Y$ 时 $H(t)$ 的均值仍为 $A(t)$。对角方差项去掉 $K$ 后至多 $e^t/m$。每个非对角项在 $K$ 中的积分，恰为两项同时过线的指示乘 $\mathbf1_K$ 在原分布与独立残差分布之间的期望差，再乘 $e^{2t}/m^2$。所以由 (3) 的单对版本，
$$
 \mathbb E[\mathbf1_K(H(t)-A(t))^2]\le e^t/m+C_b(1+t)hW
 \le h/J+C_b(1+2T)h W .
$$
在 $[u_0,t_J]$ 取含端点且间隔至多 $\epsilon$ 的等距网格，单点区间只取一点。网格上 $K$ 内有 $|H-A|>\epsilon h$ 的概率乘 $h$ 后至多
$$
 C_b(1+T)\epsilon^{-3}(J^{-1}+(1+2T)W)
 =O_{b,\gamma}((1+T)^2m^{-\gamma/20})=o(\epsilon).
$$
其余样本满足 $H(t)\le e^\epsilon(1-3\epsilon)h<h$。与第 3 节合并得到 (2)。整个比较对 $K$ 不作条件独立假设，$Y$ 与残差的独立性只在原始分解中使用。
