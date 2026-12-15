# 807　固定符号和后，超出门槛的部分只有很小的一阶影响

2026-12-15。解析证明草稿，待独立复核。沿用 [805](805-equal-block.md) 的 $D_l,H,B,M,N$ 和 [806](806-smooth-signs.md) 的 $f$。本篇和下一篇设
$$
 T^2\ge10^6 n^2,\qquad z^2\ge T^2/(16n),\qquad
 N=k+1\ge2,\qquad y=x/z\in[1,N].
$$
对 $m=-N,-N+2,\ldots,N$，令 $q=x-mz,\ h_m=y+|m|$。则
$$
 \boxed{\quad
 \left|\mathbb E[\epsilon_0 f(q-B)\mid M=m]-\frac mN f(q)\right|
 \le 2 f(q)(1+m^2/N)h_m/T^2 .
 \quad} \tag{1}
$$
$M$ 只涉及等概率符号，因而与所有超出量独立。

## 1　符号的条件矩

给定 $M=m$ 后，符号仍可交换。由和与平方和，
$$
 \mathbb E_m\epsilon_i=m/N,\qquad
 \mathbb E_m[\epsilon_i\epsilon_j]=(m^2-N)/(N(N-1))\quad(i\ne j).
$$
$\mathbb E_m$ 表示给定 $M=m$，也允许对超出量求平均。于是
$$
 |\mathbb E_m[\epsilon_0 B]|
 \le\frac{m^2+N}{N(N-1)}\,\mathbb E H
 \le(1+m^2/N)/z .
$$
这一步保留了 $\epsilon_0$。直接用 $\mathbb E H$ 在 $m$ 很小时会多出项数因子。

另有
$$
 \mathbb E_m[B^2\mid D_1,\ldots,D_k]
 \le\sum_l D_l^2+\frac{m^2}{N(N-1)}H^2.
$$
乘以 $e^{zH/(2N)}$，右端是超出量的坐标不减函数。用 805 第 3 节独立速率 $z$ 的指数变量作上界。令 $p=1-1/(2N)$，指数加权后总质量 $p^{-k}$，归一化后各速率变成 $p z$，故
$$
 \mathbb E_m[B^2 e^{zH/(2N)}]
 \le \frac{p^{-k-2}}{z^2}
 \left[2k+\frac{m^2 k(k+1)}{N(N-1)}\right]
 \le 8(N+m^2)/z^2 .\tag{2}
$$
最后用 $k=N-1$ 和 $p^{-(N+1)}\le e^{(N+1)/(2N-1)}\le e<4$。

## 2　余项

在 $q$ 和 $q-B$ 之间的任意 $t$ 上，
$$
 |f''(t)|\le60 f(q)(T^{-2}+q^2 T^{-4})e^{zH/(2N)} .
$$
事实上 $|t-q|\le H$，$|q|\le 2Nz$，所以 $|q|/T^2\le z/(4N)$。用 806 式 (2)、(4)，再用 $t^2\le2q^2+2H^2$ 和
$$
 H^2/T^2\le\frac{32N^2}{z^2 T^2}e^{zH/(4N)}
          \le e^{zH/(4N)}
$$
即得。

对 $f(q-B)$ 在 $q$ 作一阶 Taylor 展开，乘 $\epsilon_0$ 再取条件期望。零阶项为 $(m/N)f(q)$，一阶项的绝对值由 806 式 (1) 及 $|q|\le zh_m$ 给出
$$
 f(q)(1+m^2/N)h_m/T^2 .
$$
二阶余项用 (2) 和导数上界，绝对值至多
$$
 240 f(q)(T^{-2}+q^2 T^{-4})(N+m^2)/z^2 .
$$
将它除以上述一阶项的上界，得至多
$$
 240\left(\frac{N}{z^2 h_m}+\frac{Nh_m}{T^2}\right)
 \le 4320 n^2/T^2 <1 .
$$
两项相加得到 (1)。全部常数只用到 $1\le h_m\le2N$ 及篇首范围。
