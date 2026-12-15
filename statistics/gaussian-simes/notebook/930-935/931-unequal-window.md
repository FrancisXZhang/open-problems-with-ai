# 931　三条相关不等时用回归残差控制两个端点

2026-12-15。解析证明草稿，有限常数附区间核验，待独立复核。沿用 [930](930-one-edge.md) 的记号和假设。本篇证明
$$
           \boxed{\qquad v_j\ge d/10\quad\Longrightarrow\quad
                            B_{ij}\ge 0.19(v_j-u).\qquad} \tag{1}
$$

## 1　相关和门槛的范围

三元组的行列式为 $1-r^2-s^2-b^2-2rsb$。因 $s,b\ge1/3$，
$$
               0\le 1-r^2-2(1+r)/9 ,
$$
即 $r\le7/9$。同理 $s,b\le7/9$。下面令 $a=1.95$，有 $y>z\ge a$。在 930 式 (3) 的非负积分中，只取 $x\ge y$ 且 $G(x)\ge G(y)/5$ 的部分。由 $G(y)=v_j\ge G(z)/10$ 以及 $g(l)/G(l)\ge l$，
$$
 y\le\sqrt{z^2+2\log10}<1.5z,\qquad
 x\le X(y):=\sqrt{y^2+2\log5},\qquad x-y<0.7 .
$$
最后一步用 $X(y)-y\le X(a)-a<0.7$。因此 $x/y<1.36$。

若 $rx>y$，仍有 $rx-y\le(1-r)y$，因为 $x/y<1.36<2/(7/9)-1$。故在整个所取范围内
$$
 f_-\ge\phi(y/\sqrt2)/\sigma,\qquad
                  f_+/f_-\le e^{-3a^2/4}. \tag{2}
$$

## 2　负端点处的条件均值和方差要一起控制

条件于 $Z_i=x,\ Z_j=-y$，将 $Z_k$ 写成
$$
         Z_k=b y-\sqrt{1-b^2}\,\eta w+
                              \sqrt{1-b^2}\sqrt{1-\eta^2}\,N,
$$
$$
       w=\frac{x-r y}{\sqrt{1-r^2}},\qquad
       \eta=\frac{s+rb}{\sqrt{1-r^2}\sqrt{1-b^2}},
       \qquad N\sim N(0,1).
$$
这是先给定 $Z_j$ 后再给定 $Z_i$ 的回归式，行列式条件保证 $0\le\eta\le1$。

先看右尾。均值也可写成
$$
              \frac{b-s}{1+r}y-\frac{s+rb}{1-r^2}(x-y)
                            \le y/3\le z/2.
$$
方差为 $1-(s^2+b^2+2rsb)/(1-r^2)\le2/3$。因此右尾概率至多 $\bar\Phi(a\sqrt{3/2}/2)$。

再看左尾。若 $Z_k\le-z$，必须有
$$
        \eta w-\sqrt{1-\eta^2}N\ge T:=\frac{z+b y}{\sqrt{1-b^2}} .
$$
下证 $T^2-w^2>(5/4)^2$。对固定的 $x,y$，$w$ 关于 $r$ 的导数符号是 $rx-y$，故最大值在 $1/3,7/9$ 之一。前一端点给出较大值，因为
$$
 \frac{x-y/3}{\sqrt{8/9}}\ge\frac{x-7y/9}{\sqrt{32/81}}
                     \quad\Longleftrightarrow\quad x\le5y/3 .
$$
于是 $0<w\le y/\sqrt2+0.75$，且 $T\ge(z+y/3)/\sqrt{8/9}$。所以
$$
 T^2-w^2\ge \tfrac98(z+y/3)^2-(y/\sqrt2+0.75)^2 .
$$
右侧对 $y\ge z$ 递减，在 $y=1.5z$ 时为
$$
 \tfrac{45}{32}z^2-\tfrac{9}{4\sqrt2}z-\tfrac9{16},
$$
对 $z\ge a$ 递增，在 $a$ 处大于 $(5/4)^2$。这也说明 $T>w$，故左尾事件要求 $N<0$。由 Cauchy–Schwarz 不等式 $T\le\sqrt{w^2+N^2}$，得到 $N<-5/4$。左尾概率至多 $\bar\Phi(5/4)$。

## 3　增益

用 $C_+\le1$ 和 (2) 即有
$$
       C_--\frac{f_+}{f_-} C_+
       \ge1-\bar\Phi(a\sqrt{3/2}/2)-\bar\Phi(5/4)-e^{-3a^2/4}>0.71 .
$$
又 $r/\sigma\ge1/\sqrt8$。在所取窗口上，$\lambda(x)=g(x)/G(x)\le X(y)+1/X(y)<1.56 y$，只需在 $a$ 处核验最后一项，因为除以 $y$ 后递减。

在 930 式 (3) 中令 $p=G(x)/v_j$。用 [926 式 (4)](../924-929/926-uniform-two-gaps.md) 的一维积分下界，得到
$$
  B_{ij}\ge\frac{0.71}{\sqrt8}\frac{4/5}{1.56}
          \frac{\phi(y/\sqrt2)}{yG(y)}(v_j-u).
$$
由 926 第 3 节，最后的比值在 $y\ge a$ 递增。系数在 $a$ 处大于 $0.19$，即得 (1)。有限常数见[程序](../checks/check_unequal_window.py)及[输出](../results/unequal-window-checks.txt)。
