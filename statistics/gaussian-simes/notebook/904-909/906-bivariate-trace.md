# 906　普通二元密度上的比较

2026-12-15。解析证明草稿，待独立复核。沿用 [905](905-truncated-pair.md) 的 $\mathcal B(1)$，此处可取 $0<r\le1/2$。设 $x\ge y>0$，$\sigma^2=1-r^2,\ \Delta=(x^2-y^2)/2,\ E=e^\Delta$。定义
$$
 p_y(s)=\phi_\sigma(s-ry)+\phi_\sigma(s+ry),\quad
 A_0(s,y)=\frac{p_y(s)}{g(s)},\quad
 b_s=r\tanh\left(\frac{rsy}{\sigma^2}\right).
$$
本篇证明
$$
 \boxed{\qquad
 \mathcal B(1)\ \ge\ \frac59\,g(y) A_0(y,y)b_y>0.
 \qquad} \tag{1}
$$

## 1　二元表达式

两项正态密度之差与和的比为 $b_s/r$。对不含第三项限制的密度，
$$
 -\int_y^x\partial_y p_y(s)\,ds
  =r[p_y^-(x)-p_y^+(x)-p_y^-(y)+p_y^+(y)] ,
$$
因为 $\partial_y p_y^\pm=\pm r\partial_s p_y^\pm$。故
$$
 \frac{\mathcal B(1)}{g(y)}
   =A_0(y,y)(1-b_y)-A_0(x,y)[1-(E+E^{-1})b_x]. \tag{2}
$$
这里 $(1+E^2)p_y(x)/g(y)=(E+E^{-1})A_0(x,y)$。

## 2　密度比的上界

$0<b_y\le b_x\le r$。若 (2) 的方括号非正，由 $b_y\le1/2$ 即得 (1)。若方括号为正，通过
$$
 \partial_s\log A_0(s,y)=\frac{y b_s-r^2s}{\sigma^2}
                       \le\frac{s b_x}{\sigma^2}\qquad (y\le s\le x)
$$
得到 $A_0(x,y)\le A_0(y,y)e^q$，其中 $q=b_x\Delta/\sigma^2\ge0$。因此
$$
 \begin{aligned}
 \frac{\mathcal B(1)}{g(y) A_0(y,y)}
  &\ge 1-b_x-e^q(1-2b_x\cosh\Delta)\\
  &=e^q\left[(1-b_x)e^{-q}-1+2b_x\cosh\Delta\right]\\
  &\ge e^q b_x \left[2\cosh\Delta-1-\Delta/\sigma^2\right].
 \end{aligned}
$$
最后一步用 $e^{-q}\ge1-q$ 及 $1-b_x\le1$。又
$$
 2\cosh\Delta-1-\Delta/\sigma^2
       \ge 1+\Delta^2-4\Delta/3
       =(\Delta-2/3)^2+5/9,
$$
因为 $\sigma^2\ge3/4$。于是得到 (1)。

结合 905 式 (2) 和 [904 式 (5)](904-triple-trace.md)，当 $1/4\le r<1/2$ 时每个有向项有
$$
 D(u,v)\ge \tfrac59 I(x+y)A_0(y,y)b_y>0 .
$$
这里只在正定情形使用这个严格下界，$r=1/2$ 不靠取极限保留严格性。
