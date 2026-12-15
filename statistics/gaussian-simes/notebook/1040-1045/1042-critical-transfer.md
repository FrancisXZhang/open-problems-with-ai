# 1042　把交换分布的极限系数转回真实门槛

2026-12-15。解析证明草稿，待独立复核。以下设 $0<\xi,\ 0\le\theta\le\xi,\ \theta+6\xi<1/200$，$\delta=1-\alpha=c_0m^{-\xi}$，$c_0>0$。用 [1031](../1029-1034/1031-growing-margin.md) 的记号与条件，$a=z_t,\ t=\alpha/m$。假设合并后所有质量倍数至多 $h=O(m^\theta)$。

## 1　比较目标

像 [1031 第 3 节](../1029-1034/1031-growing-margin.md) 那样，取 $C$ 中两个位置，倍数 $i,j$，实际质量 $x=it,\ y=jt$。计算双项余量 $P$ 时，使这对与其余项独立，保留外部各项间的真实相关。假定三道强制门槛与星号独立模型的全变差误差为 $O(K^{-8})$，并且独立外部满足 [1035 第 1 节](../1035-1039/1035-exchange-product.md) 的条件，特别是 $c=\delta+O(K^{-8})$。这些条件由 1031 的违反序列归约给出。若外部已独立，也可以直接令真实模型与星号模型相同。

令 $r$ 为这一对的相关绝对值，$0<r\le\rho_2$。星号外部用 [1040](1040-critical-laws.md) 的 $\nu,B=\int v^2d\nu(v)$，取子列使
$$
          \frac{\log B}{\log m}\to\zeta\in[0,\theta] .
$$
因 $\delta\ge K^{-1/2}$，有 $c/\delta\to1$。以下证明
$$
       \frac{\delta P}{xy\,a^2r^2}
             \ \ge\ (1-2\xi-\zeta)c K_\nu(i,j)-o(1) . \tag{1}
$$
若真实外部就是独立外部，则 $P$ 关于这对相关的二次系数 $C_{ij}$ 满足
$$
             \frac{\delta C_{ij}}{xy\,a^2}
                   =(1-2\xi-\zeta)c K_\nu(i,j)+o(1). \tag{2}
$$

## 2　有界比值内的下界

记 $U_x=Q(x),\ U_y=Q(y),\ W=Q(x+y)$，均为实际质量。先固定 $R>1$。对第一方向，限于 $W\le Kt,\ W/U_x\le R$。由 [1030 第 1、2 节](../1029-1034/1030-uniform-pair.md)，将其中的常数 4 换成固定的 $\log R$，第一项条件余量至少为
$$
           (1-o_R(1))x r^2 W z_W^2\log(W/U_x).
$$
具体地，在 $1/T\le\ell\le1$ 上，
$z_{\ell U_x}-z_W\le(\log T+\log R)/z_W$，故长度下界中可保留 $1-o_R(1)$。其余配置只用非负性。交换 $x,y$ 计算第二方向。除以 $xy\,a^2r^2$ 后，所用有界函数至多 $2K\log R$，所以能按全变差换到星号外部，损失 $o_R(1)$。

用 [1029](../1029-1034/1029-exchange-pair.md) 配对，$u,v$ 为两批各自的质量倍数，$w=u+v$。定义
$$
 D_R(u,v)=\frac wv\log(w/u)\mathbf1_{\{w/u\le R\}}
                 +\frac wu\log(w/v)\mathbf1_{\{w/v\le R\}} .
$$
因为 $(1+1/s)\log(1+s)\le1+\log(1+s)$，$D_R\le 2+2\log R$。令
$$
        q(w)=\begin{cases} z_{tw}^2/a^2,& 1\le w\le K,\\0,&\text{其余}.\end{cases}
$$
[1035 式 (3)](../1035-1039/1035-exchange-product.md) 对有界函数 $qD_R$ 适用，故用该篇独立的 $U,V$ 得
$$
          \frac{\delta P}{xy\,a^2r^2}
                 \ge \mathbb E[q(U+V)D_R(U,V)]-o_R(1). \tag{3}
$$
这里乘入的 $\delta/c$ 可换成 1。

由 [1040 第 2 节](1040-critical-laws.md) 的统一对数矩，
$$
     \frac{\log(U+V)}{\log m}
           =\frac{\log(B/c^2)}{\log m}+o_{\Pr}(1)
                         \ \xrightarrow{\Pr}\ 2\xi+\zeta .
$$
又由 [1035](../1035-1039/1035-exchange-product.md) 得 $\Pr(U+V>K)=o(1)$。正态尾界给出 $q(U+V)\to1-2\xi-\zeta$ 依概率成立。对固定 $R$，在 (3) 右端可将 $q$ 换为这个极限。由 1040 的一致矩界，$\mathbb E(D-D_R)\to0$ 在所有所用分布上一致，其中 $D$ 为该篇双向函数。确实，截掉任何方向都要求 $|\log(U/V)|\ge\log(R-1)$。先令 $m$ 趋于无穷再令 $R\to\infty$，用 [1040 式 (2)](1040-critical-laws.md) 得 (1)。

## 3　独立外部的二次系数

用 [1008 式 (2)](../1007-1009/1008-all-deletions.md)，记 $\mu_0(s)=2z_s\phi(z_s)/s$。在 $W>Kt$ 的真实独立样本中，第一方向的条件二次系数至多 $x\mu_0(t)/2$，因为 $W\mu_0(W)\le1$。其概率至多 $t^{20}$，除以 $xy a^2$ 后贡献为 $O(t^{19})$。第二方向同理。

其余配置按 [1029 第 1 节](../1029-1034/1029-exchange-pair.md) 配对并乘 $c$。则 $c C_{ij}/(xy a^2)$ 除去上述尾部后等于 $\sum_{w\le K}c b_{AB} f_t(u,v)$，其中
$$
 f_t(u,v)=\frac{\mu_0(tw)}{2a^2}
    \left[\frac wv\big(\mu_0(tu)-\mu_0(tw)\big)
                   +\frac wu\big(\mu_0(tv)-\mu_0(tw)\big)\right].
$$
在整个 $w\le K$ 区间，[1010 第 1 节](../1010-1015/1010-deletion-limit.md) 的计算给出
$$
                   f_t(u,v)=q(w)D(u,v)+o(1)D(u,v).
$$
事实上 $\mu_0(tw)=z_{tw}^2+O(1)$，对数尺度导数在 $(0,Kt]$ 上一致趋于 $-2$。因此即使某个对数非常小，误差也按该对数的比例控制。

还需核对无界的 $D$ 在有限权重和中也一致可积。按 [1035 第 2 节](../1035-1039/1035-exchange-product.md)，在两列互异且 $w\le K$ 上，有限权重 $c b_{AB}$ 与独立列概率之比一致趋于 1。因此有限和中非负的 $D^2$ 的期望上界为 $(1+o(1))\mathbb E D(U,V)^2=O(1)$。可截断后再用 1035 式 (3)，也可对独立列中被丢掉的 $o(1)$ 概率用 Cauchy–Schwarz。由此加权和等于 $\mathbb E[q(U+V)D(U,V)]+o(1)$，即 $(1-2\xi-\zeta)c K_\nu(i,j)+o(1)$。再用 $\delta/c\to1$，得到 (2)。
