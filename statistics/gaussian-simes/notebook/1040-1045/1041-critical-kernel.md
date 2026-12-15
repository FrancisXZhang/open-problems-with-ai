# 1041　临界系数从 4 过渡到四倍自然对数 2

2026-12-15。解析证明草稿，待独立复核。沿用 [1040](1040-critical-laws.md)。

## 1　单位外部

对 $A\ge0$ 定义
$$
 \mathcal K(A)=4\log2+
    4\int_0^\infty\frac{e^{-y}}{2A+y}
           \left(\frac{1-e^{-y}}y-e^{-y}\right)dy . \tag{1}
$$
括号严格为正，零点附近为 $y/2+O(y^2)$。因此 $\mathcal K$ 连续且严格递减，在无穷远趋于 $4\log2$。在 0 处积分项除以 4 等于
$$
       \int_0^1 \log\frac{2}{1+s}\,ds=1-\log2 ,
$$
因为 $(1-e^{-y})/y=\int_0^1 e^{-sy}ds$，交换非负积分后使用对数积分恒等式。故 $\mathcal K(0)=4$。

我们有
$$
    c\downarrow0,\quad i\ge1,\quad ci\to A
        \quad\Longrightarrow\quad
                   c K_{1-c}(i,i)\longrightarrow\mathcal K(A). \tag{2}
$$
$A=0$ 时由 [1040 式 (3)](1040-critical-laws.md) 已得。若 $A>0$，在 [1016 式 (4)](../1016-1022/1016-marked-exterior.md) 中把积分变量换成 $y/i$，再把等式乘 $c$。用
$$
      H_i(y)=\frac i c\left(\frac yi-(1-c)(1-e^{-y/i})\right),
$$
得到
$$
       cK_{1-c}(i,i)=2+2\int_0^\infty e^{-y}
             \frac{H_i(y)-(1-e^{-y})}{H_i(y)^2}\,dy .
$$
$H_i(y)\to H_0(y)=y+y^2/(2A)$，且 $y\le H_i(y)\le y+y^2/(2ci)$。分式一致有界，由支配收敛可代入极限。按 [1017 式 (1)](../1016-1022/1017-mass-comparison.md) 直接对这个极限积分分部积分，线性参照为 $y$，相应的 $f=1/y-1/H_0=1/(2A+y)$，$-f'-f^2=0$。边界因子含 $e^{-y}(1-e^{-y})f$，两端均为零。于是得到 (1)，证明 (2)。

## 2　非单位外部的下界

当外部倍数都至少为 1、总质量 $\int v\,d\nu=1-c$ 且 $(i+j)/2\le g$ 时，由 [1017 第 1 节](../1016-1022/1017-mass-comparison.md) 和 [1018 第 1 节](../1016-1022/1018-degree-coefficient.md)，
$$
                c K_\nu(i,j)\ge c K_{1-c}(g,g).
$$
因此只要 $g\ge1,\ cg\to A$，下极限至少为 $\mathcal K(A)$。若再有 $hc/B\to0$，则 [1040 式 (3)](1040-critical-laws.md) 已把左侧精确极限提高到 4。对于下一篇的应用，$g$ 控制一对代表的平均倍数，$h$ 控制所有代表的最大倍数，两者可以不同。
