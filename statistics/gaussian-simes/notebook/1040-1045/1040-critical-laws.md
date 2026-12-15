# 1040　大门槛不集中时，交换分布的尺度和极限

2026-12-15。解析证明草稿，待独立复核。续 [1035](../1035-1039/1035-exchange-product.md)。当 [1037](../1035-1039/1037-joint-rates.md) 中的副本数乘 $1-\alpha$ 不再趋于无穷，原来的集中性估计不能给出匹配常数。这里改用交换后的两份独立随机量。

## 1　质量测度和尺度

取非负有限测度 $\nu$，支持于 $[1,h]$，定义
$$
    \int v\,d\nu(v)=1-c,\qquad B=\int v^2\,d\nu(v),\qquad
        0<c\to0,\qquad ch\le C_0 .
$$
于是 $1-c\le B\le h$。设 $1\le i,j\le h$，取独立的 $U,V$，使用 [1035 式 (2)](../1035-1039/1035-exchange-product.md) 的变换
$$
 L_i(x)=\mathbb E e^{-xU}=\frac{c}{H'(\psi(x))} e^{-i\psi(x)},\quad
 H(y)=y-\int (1-e^{-vy})d\nu(v),\quad \psi=H^{-1} .
$$
$V$ 用 $j$ 替代 $i$。对非离散测度可直接用 [1016 式 (1)、(3)](../1016-1022/1016-marked-exterior.md) 中第一道门槛的边际分布。各组参数可共同变化。取
$$
                 L=B/c^2,\qquad X=U/L,\qquad Y=V/L .
$$
由变换求导得 $\mathbb E X=1+ic/B$，同理 $\mathbb E Y=1+jc/B$，均一致有界。

## 2　对数的一致矩

对 $0<s\le1$ 有
$$
                     \Pr(X\le s)\le C s^{1/4}. \tag{1}
$$
写 $y=\psi(1/(sL))$。由 $H(y)\le cy+B y^2/2$，
$$
                 y\ge \frac cB(\sqrt{1+2/s}-1)\ge c/(2B\sqrt s) .
$$
又由 $1-e^{-x}\ge x/(1+x)$，有
$$
 H'(y)\ge c+\frac{B y}{1+h y},
 \qquad H'(y)\ge c+(1-c)\frac{y}{1+y}.
$$
用 $\Pr(X\le s)\le e L_i(1/(sL))$，当 $c\le1/2$ 时分别得
$$
        \Pr(X\le s)\le C(\sqrt s+1/B),\qquad
        \Pr(X\le s)\le C(B\sqrt s+c).
$$
若 $B\ge s^{-1/4}$，用第一式。否则用第二式，因 $U\ge1$，事件非空时 $s\ge c^2/B$，故 $c\le\sqrt{sB}\le s^{3/8}$。于是 (1) 成立，$Y$ 也一样。结合第一矩的 Markov 界，$|\log X|,|\log Y|,|\log(X+Y)|$ 具有任意固定阶的一致矩界。

定义
$$
      D(u,v)=\frac{u+v}{v}\log\frac{u+v}u
                    +\frac{u+v}{u}\log\frac{u+v}v .
$$
$D(U,V)=D(X,Y)$。由 $(1+1/r)\log(1+r)\le1+\log(1+r)$，得
$$
       D(X,Y)\le 2+2\log2+|\log X-\log Y| .
$$
因此该量也有任意固定阶的一致矩界。由 [1016 式 (1)、(2)](../1016-1022/1016-marked-exterior.md) 或直接把 [1035](../1035-1039/1035-exchange-product.md) 的乘积权重与两个方向分别比对，
$$
          \boxed{\qquad \mathbb E D(U,V)=c K_\nu(i,j).\qquad} \tag{2}
$$
第一方向的联合分布只有一个 $c$ 因子及 $j/v$，而两个第一门槛的乘积分布带 $c^2$。因此 $c A_{ij}(\nu)/(ij)$ 对应 $D$ 中的第一项，第二项同理。

## 3　两个极限

若 $hc/B\to0$，则 $(X,Y)$ 依分布趋于两个独立的自由度为 1 的卡方变量。证明时固定 $x>0$，取 $y=\psi(x/L)$，$z=By/c$。由 $H(y)\ge cy$ 有 $0\le z\le x$。因为 $\int v^3\,d\nu(v)\le h B$，Taylor 展开给出
$$
     x=z+z^2/2+O_x(hc/B),\qquad
        H'(y)/c=1+z+O_x(hc/B).
$$
所以 $z\to\sqrt{1+2x}-1$，$iy,jy\to0$，各自变换趋于 $(1+2x)^{-1/2}$，即所述极限。用 (1) 的一致可积性，
$$
          \boxed{\quad hc/B\to0\quad\Longrightarrow\quad
                       c K_\nu(i,j)\to4 .\quad} \tag{3}
$$
具体地，若 $X_0,Y_0$ 为两个独立的此种卡方变量，则 $X_0/(X_0+Y_0)$ 与 $\cos^2 s$ 同分布，$s$ 在 $(0,\pi/2)$ 均匀。于是
$$
   \mathbb E D(X_0,Y_0)
      =\frac4\pi\int_0^{\pi/2}\frac{-\log(\cos^2 s)}{\sin^2 s}\,ds=4 .
$$
最后一式对 $-(\cot s)'$ 分部积分，边界积为零，所得被积函数为 2。

另一个情形取 $\nu=(1-c)\delta_1$，允许两个端点 $i=j$ 满足 $ic\to A\in[0,\infty)$。此时外部最大倍数为 1，以上 Taylor 展开中的余项可用 $O_x(c/B)$，无须端点也为 1。两个变换均趋于
$$
           \frac{\exp[-A(\sqrt{1+2x}-1)]}{\sqrt{1+2x}} . \tag{4}
$$
取 $h\ge i$ 且 $ch$ 有界即有第 2 节的统一对数矩。由此 (2) 的极限只依赖于 $A$。下一篇给出极限的单积分及单调性。
