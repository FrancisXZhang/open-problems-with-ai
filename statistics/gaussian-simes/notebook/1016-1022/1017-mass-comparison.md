# 1017　两项质量的平衡与外部质量的比较

2026-12-15。解析证明草稿，待独立复核。采用 [1016 式 (4)](1016-marked-exterior.md)。只在本篇的积分比较中，允许外部质量倍数落在任意正紧区间，且 $i,j$ 可以是任意正数。固定 $\lambda<1$ 和 $c=1-\lambda$。

## 1　总量固定，越平衡越小

令 $p=(i+j)/2,\ z=|j-i|/2$。对每个 $y>0$，
$$
  D=2e^{-py}\cosh(zy),\qquad
  B=2e^{-py}\int_0^y e^{-px}\cosh(z(y-x))\,dx .
$$
当 $p$ 固定，$z$ 增大时，$D,B$ 的增量满足 $0\le\Delta B\le y\Delta D$。因为对 $z_2>z_1\ge0$，$\cosh(z_2 u)-\cosh(z_1 u)$ 随 $u\ge0$ 增加。再由 $H\ge cy$，有
$$
           H\Delta D-c\Delta B\ge0 .
$$
故 $K_\nu(p-z,p+z)$ 随 $z$ 增加，且只要 $z$ 严格增加就严格增加。

## 2　分离外部影响

用 $K_{\rm lin}$ 表示把积分中的 $H$ 换为 $cy$ 的结果。相当于无外部时的系数除以 $c$，由 [1016 式 (2)](1016-marked-exterior.md) 得
$$
 K_{\rm lin}(i,j)=\frac{i+j}{c}
       \left(\frac1j\log\frac{i+j}i+\frac1i\log\frac{i+j}j\right).
$$
为比较外部，令
$$
 f_H=\frac1y-\frac cH,\qquad
 T_H=-f_H'-f_H^2=\frac{c}{H^2}\left(\frac{2H}y-H'-c\right),
 \qquad L=\frac{2B}y-D-B' .
$$
代入式 (4) 的差，乘 $c$ 后被积函数为 $f_H(2B/y-D)-f_H^2 B$。以 $f_H'+T_H$ 代替 $-f_H^2$ 并分部积分，得
$$
         c(K_\nu-K_{\rm lin})=\int_0^\infty (f_H L+T_H B)\,dy . \tag{1}
$$
$H=cy+O(y^2)$ 有收敛的 Taylor 展开，故 $f_H,T_H$ 在零点附近有界，$B(0)=0$。无穷远处 $B,D$ 指数衰减，没有边界项。

## 3　比较两个外部函数

当 $\lambda>0$ 时记 $\widehat\nu(dv)=v\nu(dv)/\lambda$，这是概率测度。设 $v\ge u>0$ 几乎处处，记 $H_u(y)=y-\lambda(1-e^{-uy})/u$。下文证明
$$
        f_H-f_{H_u}\ge0\ \text{且单调不增},\qquad
        T_H\ge T_{H_u}\ge0 . \tag{2}
$$
定义
$$
 m(x)=\frac{1-e^{-x}}x,\qquad h_\lambda(x)=1-\lambda m(x),\qquad
 P(x)=1+e^{-x}-2m(x).
$$
于是 $H/y=\mathbb E_{\widehat\nu}h_\lambda(vy)$ 随 $y$ 增加，且至少为 $H_u/y$。此外
$$
 \frac{H-H_u}{y^2}=
 \lambda\,\mathbb E_{\widehat\nu}\int_0^1\int_u^v s e^{-swy}\,dw\,ds .
$$
故此式非负且不增。乘上 $c/[(H/y)(H_u/y)]$ 即为 $f_H-f_{H_u}$。

对于第二项，
$$
       y^2 T_H=c\lambda\,\frac{\mathbb E_{\widehat\nu} P(vy)}
                                     {(\mathbb E_{\widehat\nu}h_\lambda(vy))^2}.
$$
$P>0$ 来自指数函数严格凸，用梯形面积与积分比较。若 $P/h_\lambda^2$ 随 $x>0$ 增加，则用
$$
    \mathbb E P(vy)\ge
       \frac{P(uy)}{h_\lambda(uy)^2}\mathbb E h_\lambda(vy)^2
    \ \ge\ \frac{P(uy)}{h_\lambda(uy)^2}(\mathbb E h_\lambda(vy))^2
$$
即得 (2)。

验证该单调性。$P'h_\lambda-2Ph_\lambda'$ 关于 $\lambda$ 仿射，只需考察两端。$\lambda=0$ 用 $x^2e^xP'=2e^x-2-2x-x^2>0$。$\lambda=1$ 时直接化简得
$$
 x^3e^{2x}(P'h_1-2Ph_1')=
      2e^{2x}-(x^3-x^2+4x+4)e^x+x^2+4x+2 . \tag{3}
$$
零至五次项全消去。对 $n\ge6$，$x^n$ 系数乘 $n!$ 是
$$
 b_n=2^{n+1}-n^3+4n^2-7n-4,\qquad
 b_6=10,\qquad b_{n+1}-2b_n=n(n-3)(n-4)>0.
$$
所以 (3) 严格为正。这完成 (2) 的验证。$\lambda=0$ 时 $H=H_u=y$，$f_H=T_H=0$。

## 4　一个不依赖度数的下界

取 $i=j=p$。此时
$$
 L=4e^{-py}\big(m(py)-e^{-py}\big)>0 .
$$
因为 $f_H\ge0$ 且 $T_H\ge0$，式 (1) 与第 1 节给出
$$
             K_\nu(i,j)\ge K_\nu(p,p)\ge\frac{4\log 2}{1-\lambda}. \tag{4}
$$
$\lambda>0$ 时第二步严格。对不相等的质量，$L$ 可能变号。[下一篇](1018-degree-coefficient.md)将用积分而非逐点比较处理这个问题。
