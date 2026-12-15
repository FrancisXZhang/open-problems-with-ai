# 962　成对保留两个端点，相关趋近零时仍有平方量级的增益

2026-12-15。解析证明草稿，待独立复核。以下 $a=1.95,\ \sigma^2=1-r^2,\ 0<r\le1/2$，$G,g,\lambda$ 见 [961](961-forced-moments.md)。比较给定一个端点 $x$ 时的两个条件密度
$$
 f_+(x,l)=\phi((l-rx)/\sigma)/\sigma,\qquad
 f_-(x,l)=\phi((l+rx)/\sigma)/\sigma.
$$
记 $w_0=r l^2/\sigma^2$，
$$
 L(r,l)=\frac{\exp(-r w_0)}{\sigma^3}\frac{\sinh w_0}{w_0}.
$$
这里的 $L$ 是增益因子，与 [936](../936-941/936-triangular-loss.md) 中的积分不同。本篇证明对 $x\ge l\ge a,\ G(x)\ge G(l)/8$，
$$
 \boxed{\qquad
  \frac{r(f_+(x,l)-f_-(x,l))}{G(l)\lambda(x)}
       \ \ge\ r^2 l^2 L(r,l)\ \ge\ r^2 l^2 .
 \qquad} \tag{1}
$$

## 1　固定 $l$ 后可用 $x=l$

对 $w>0$ 有
$$
       w\coth w-1\ge\frac{w^2}{3+w^2/5}. \tag{2}
$$
将 $(15+w^2)(w\cosh w-\sinh w)-5w^2\sinh w$ 展开，$w^{2n+1}/(2n+1)!$ 的系数是 $8n(n-1)(n-2)$，均非负。

令 $w=rxl/\sigma^2$。对 $x$ 取对数导数，有
$$
 x\partial_x\log[(f_+-f_-)/x]=w\coth w-1-r^2x^2/\sigma^2 .
$$
令 $q=rx/l$，上式的最后一项为 $-wq$。只需证明
$$
                     \coth w-1/w\ \ge\ q. \tag{4}
$$
由 $\lambda(s)\ge s$，有 $x^2\le l^2+2\log8$。于是
$$
 q\le\frac12\sqrt{1+2\log8/a^2}<0.724,\qquad
 r^2=q^2l^2/x^2\ge\frac{a^2}{a^2+2\log8}q^2>0.477q^2 .
$$

* 若 $0<w\le2$，由 (2) 得 $\coth w-1/w\ge w/(3+w^2/5)\ge w/3.8$。而 $q=w\sigma^2/l^2\le w/a^2<w/3.8$。
* 若 $w\ge2,\ q\le1/2$，用 $\coth w-1/w\ge1-1/w\ge1/2$。
* 若 $w\ge2,\ 1/2\le q\le0.724$，有
$$
 q(1-q)l^2-\sigma^2
     \ge a^2q(1-q)+0.477q^2-1>0 .
$$
右端为凹二次式，在两个端点的值分别为 $0.069875$ 和 $0.009862712$。由 $w=ql^2/\sigma^2$ 得 $w(1-q)\ge1$，再用 $\coth w\ge1$ 即得 (4)。

三种情形都证明了所需导数非负。

另一方面，
$$
 x/\lambda(x)=\int_0^\infty \exp(-u-u^2/(2x^2))\,du
$$
随 $x$ 增加。这由正态尾概率换元得到。因此 (1) 左端在给定区间上不小于其在 $x=l$ 的值，代入后恰为 $r^2 l^2 L(r,l)$。

## 2　因子 $L$ 递增且至少为 1

对固定 $r$，$\log L$ 关于 $w_0$ 的导数为 $\coth w_0-1/w_0-r$，因 $\sinh w_0>w_0$ 而递增。在 $l^2=b=15/4$ 时，由 (2) 只需 $w_0/(3+w_0^2/5)\ge r$。代入 $w_0=rb/\sigma^2$，该条件等价于
$$
 b\ge3\sigma^2+\frac{r^2 b^2}{5\sigma^2}.
$$
因 $\sigma^2\ge3/4$，右端不超过 $3+(3/4)r^2\le51/16<15/4$。故只需在此起点验证 $L\ge1$。

由 (2) 除以 $w$ 再从 0 积分，$\log(\sinh w/w)\ge(5/2)\log(1+w^2/15)$。设 $s=r^2/(1-r^2)\in(0,1/3]$，在起点得到
$$
 \log L\ge H(s)=\tfrac32\log(1+s)-\tfrac{15}{4}s
                     +\tfrac52\log(1+\tfrac{15}{16}s(1+s)).
$$
直接求导，
$$
 4(1+s)(16+15s+15s^2)H'(s)=6+75s-60s^2-225s^3>0 .
$$
因 $60s+225s^2\le45$，又 $H(0)=0$，即得 (1)。

## 3　从较大的门槛保留更多增益

令 $\eta(r)=5r/(3(1+r))$。有
$$
      l^2 L(r,l)\ge a^2 (G(a)/G(l))^{\eta(r)} . \tag{3}
$$
事实上左侧的对数对 $l^2/2$ 求导得到
$$
       \frac{2r}{\sigma^2}(\coth w_0-r)\ge\frac{2r}{1+r}.
$$
而右侧的对应导数为 $\eta(r)\lambda(l)/l\le(6/5)\eta(r)$，因为 $\lambda(l)/l$ 递减且 $\lambda(a)/a<1.2$。从 $l=a$ 用第 2 节的结论即可。常数见[程序](../checks/check_full_cube.py)。

## 4　更正记录

2026-12-15。首版第 1 节和第 2 节在代入 (2) 的时候漏掉因子。第 1 节若直接代入，所需条件为 $l^2\ge3\sigma^2+r^2x^2l^2/(5\sigma^2)$，它不足以覆盖所需的全部参数。现改用 (4) 的三个情形。第 2 节已写出完整代入式。核验脚本同步增加门槛比和二次式的端点检查。式 (1)、式 (3) 的陈述和后续使用的常数不变。
