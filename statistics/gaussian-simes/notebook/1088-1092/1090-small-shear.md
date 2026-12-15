# 1090　用一个方向上的平移控制两组间的弱相关

2026-12-15。解析证明草稿，待独立复核。沿用 [1088](1088-weak-bridge.md)、[1089](1089-outer-measure.md) 的记号，$\delta\le10^{-5}$。本篇给出单行界
$$
            \mathbb E[f(Q)-f(Q^+)]
                     \le900\delta s^4e^{-0.94t}. \tag{1}
$$
固定本组成员 $i$ 与组外符号 $\epsilon$。仍令 $A_0,A,A^+,B,B^+$ 为 1089 第 1 节的事件。

## 1　只移动另一组的一个参考方向

任取 $b\in D'$，令 $e=v_b/\sqrt{1-r_b^2}$。由高斯残差协方差公式，
$$
 \langle v_j,e\rangle=\frac{\rho_{jb}-r_j r_b}{\sqrt{1-r_b^2}}
 \begin{cases}
 \ge c-\delta^2 & j\in D',\\
 \text{绝对值至多 } 2\delta/\sqrt{1-\delta^2} & j\in D .
 \end{cases}
$$
定义 $\ell=1+8\delta^2$ 及变换
$$
             \mathcal T(x,y,U)=(\ell x,y,U+3\epsilon\delta x e).
$$
它把 $A^+$ 中的点送入 $A$。在本组，增加的 $8r_j\delta^2 x$ 足以抵偿至多 $6\delta^2 x/\sqrt{1-\delta^2}$ 的平移损失。在组外，变换后 $\epsilon Y_j$ 至少为
$$
       \epsilon V_j+(3(c-\delta^2)-\ell)\delta x
                       \ge\epsilon V_j+\delta x .
$$
同一个候选集便可使用。若变换后只用本组就够，即 $\mathcal T(x,y,U)\in A_0$，则在原残差和 $x'=(1+16\delta^2)x$ 下也能只用本组，理由是再次增加的投影足以补偿反向平移。记 $\ell'=1+16\delta^2$。因此
$$
  \mathbf1_{B^+}\le \mathbf1_B\circ\mathcal T+\mathbf1_L,\qquad
  L=B^+\cap\{(x,y,U)\notin A_0,\ (\ell'x,y,U)\in A_0\}.
$$
由 1089 的估计，$\nu(B)\le\nu(B^+)<\infty$。记变换后测度相对 $\nu$ 的密度为 $r$。于是
$$
    \nu(A^+\setminus A)=\nu(B^+)-\nu(B)
                \le\int_B (r-1)_+\,d\nu+\nu(L). \tag{2}
$$
保留 $B$ 和 $L$ 的范围很重要，$\nu$ 在其他区域未必有限。

## 2　密度变化

变换中的雅可比为 $\ell$。对输出点写 $z=3\epsilon\delta x/\ell$，则
$$
 r=\mathbf1_{\{x\ge\ell y\}}\ell^{-1}
       e^{(1-\ell^{-2})x^2/2}
       \exp(z\langle U,e\rangle-z^2/2).
$$
最后的指数随机变量对 $U$ 的均值为 1，方差为 $e^{z^2}-1$。记 $u=\delta x$。由 $(1-\ell^{-2})/2\le8\delta^2$，用三角不等式，
$$
 \|(r-1)_+\|_{L^2(\gamma)}
       \le e^{8u^2}\sqrt{e^{9u^2}-1}+e^{8u^2}-1
       \le5u e^{20u^2}.
$$
末步用 $e^v-1\le ve^v$ 对 $v\ge0$ 成立及 $4u\le1+12u^2$。由于 $g(x)\int_a^x g(y)G(y)^{-2}dy\le\lambda(x)$，对任意 $R\ge a$，
$$
 \left(\int_{x\le R}(r-1)_+^2\,d\nu\right)^{1/2}
 \le5\delta e^{20\delta^2R^2}
       \left(\int_a^R x^2\lambda(x)\,dx\right)^{1/2}
 \le5\delta e^{20\delta^2R^2}\sqrt{R^4/4+R^2/2}.
$$

在 $x\le4s$ 时，末尾根号至多 $\sqrt{72}s^2$。由 Cauchy 不等式和 1089 式 (2)，
$$
 \int_{B,\ x\le4s}(r-1)_+\,d\nu
       \le 5\sqrt{72\cdot12}\,\delta s^4 e^{320\delta^2s^2-0.95t}
       \le150\delta s^4 e^{-0.94t}.
$$
在 $ns\le x<(n+1)s$，$n\ge4$，取 $R=(n+1)s$，以 $R^2$ 放宽根号。用 1089 式 (3)，该段贡献至多
$$
     14\delta (n+1)^2s^2 e^{-0.18n^2s^2}.
$$
因 $0.18 n^2>0.94$ 且
$$
     \sum_{n\ge4}(n+1)^2e^{-0.18n^2}
       \le\frac{25 e^{-2.88}}{1-1.44e^{-1.62}}<2 ,
$$
尾部合计至多为 $28\delta s^2e^{-0.94t}$。这里 $1.44e^{-1.62}$ 是相邻项比值的上界。

## 3　移动后单用本组就能成功的部分

固定 $y$ 和 $U$，$A_0$ 关于 $x$ 是一个右半轴或空集，因为所有本组投影随 $x$ 递增。在 $[y,R]$ 中原来不在 $A_0$、放大至 $\ell'x$ 后进入 $A_0$ 的位置，长度至多 $(\ell'-1)R$。对 $x$ 的密度用 $g(y)$ 放宽，故
$$
           \nu(L,\ x\le R)
             \le16\delta^2 R \int_a^R\lambda(y)^2\,dy
             \le16\delta^2R^4 .
$$
末步用 $\lambda(y)\le(1+1/1.95^2)y$。同时 $L\subseteq B^+$，因此还可用 1089 的边界。取两个上界的几何平均，在 $x\le4s$ 部分得
$$
           \nu(L,\ x\le4s)\le\sqrt{4096\cdot12}\,\delta s^4e^{-0.95t}
                             \le222\delta s^4 e^{-0.94t}.
$$
尾部每段取 $R=(n+1)s$，同理至多为
$\sqrt{16\cdot7}\,\delta (n+1)^2s^2 e^{-0.19n^2s^2}$，合计小于或等于 $22\delta s^2 e^{-0.94t}$。

代入 (2)，每个符号的系数之和至多为 $150+28+222+22=422$。对两种符号相加并放宽至 900，由 1089 式 (1) 得本篇 (1)。全过程只在残差的一个单位方向上改变高斯密度，未使用整个协方差矩阵的密度或逆。
