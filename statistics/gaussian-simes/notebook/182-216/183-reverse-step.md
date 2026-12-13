# 183　逐档比较的障碍，三项等权且水平 5% 即可

2026-12-13。局部推导草稿，未独立复核。这里检验一种按原始计数、从末档往前的证明方法。不同于 [79](../051-100/79-boundary-shares.md) 中把最终拒绝概率按坐标分摊的比较，这次在每一步已经对所有坐标取和。仍可能有一步的方向错误。

## 1　精确的期望差

设 $p_i=G(|Z_i|)$，$G=2\bar\Phi$，各 $Z_i$ 是联合中心高斯，方差 1。等权时令
$$
t=\alpha/m,\quad N_k=\#\{i:p_i\le kt\},\qquad
K_k=\{N_j<j\text{ 对每个 }k\le j\le m\}.
$$
从 $N_m/m$ 出发，仅在 $K_k$ 上将 $N_k/k$ 换为 $N_{k-1}/(k-1)$，依次取 $k=m,\ldots,2$。若首次越线，值恰为 1，因为上一档未越线且计数不会增加。所有档都未越线时最后为零。起始值的期望为 $\alpha$，故拒绝概率 $F$ 满足
$$
F-\alpha=\sum_{k=2}^m \Delta_k,\qquad
\Delta_k=E\left[\mathbf1_{K_k}
 \left(\frac{N_{k-1}}{k-1}-\frac{N_k}{k}\right)\right]. \tag{1}
$$
写 $E=\{N_m=m\}$。甚至可以检查从末档直接换到任意较早一档的期望变化
$$
T_l=E\left[\mathbf1_{K_m}\left(\frac{N_l}{l}-\frac{N_m}{m}\right)\right]
=P(E)\left(1-E[N_l/l\mid E]\right)\quad(1\le l<m). \tag{2}
$$
用到未乘指示时两个分数的期望相同。$T_{m-1}=\Delta_m$，其余 $T_l$ 只是辅助比较，跳档可能漏掉越线或使分数大于 1。下文证明 $\Delta_3>0$，而 [184](184-cone-last.md) 中有一个模型使所有 $T_l>0$。

## 2　三项的计算

取 $m=3$，每对相关系数都是 $-1/2$，等价于在平面上向相隔 $120^\circ$ 的三个单位向量投影。$Z_1+Z_2+Z_3=0$。令
$$
a=G^{-1}(\alpha),\qquad b=G^{-1}(2\alpha/3),\qquad
J(x,a)=\int_x^\infty\phi(u)\bar\Phi((u+2a)/\sqrt3)\,du.
$$
这是 $P(Z_1\ge x,Z_2\ge a)$。以下假设 $a^2\ge7/2$，包含 $\alpha=1/20$，因为由 $G(x)>2\phi(x)x/(1+x^2)$ 得 $G(\sqrt{7/2})>1/20$。正态风险率 $R(x)=\phi(x)/\bar\Phi(x)>x$，故
$$
b-a<\log(3/2)/a,\qquad b\le25a/22<2a.
$$

在 $E$ 上，恰有两项同号，剩下那一项的绝对值是它们绝对值之和，必超过 $b$。六种符号情形等概率，取同号的两项为正时，第三项自动满足要求。故
$$
P(E)=6J(a,a),\qquad
\boxed{\ \Delta_3=6J(a,a)\left(\frac12-\frac{J(b,a)}{J(a,a)}\right)>0.\ } \tag{3}
$$
严格性见下一节。另一方面 [143](../142-181/143-near-grid.md) 的三条等距等权直线情形给出 $F<\alpha$。因此在这组例子中 $\Delta_2<-\Delta_3$。即使不用 143，第 3 节对单一步骤的严格符号也成立。混入充分小的独立噪声并保持方差为 1，(3) 的正号仍成立，因为确定期望值的有限个切点都没有边际原子。

## 3　不依赖极小概率积分的符号证明

令 $f(x)=\phi(x)\bar\Phi(v)$，$v=(x+2a)/\sqrt3$，则
$$
L(x)=-(\log f)'(x)=x+R(v)/\sqrt3,\qquad L'(x)\ge1 .
$$
用 $R'=R(R-x)>0$。所以 $f(x+u)/f(x)\le e^{-uL(x)-u^2/2}$ 对 $u\ge0$ 成立。积分后取倒数，
$$
-\partial_x\log J(x,a)=f(x)/J(x,a)\ge R(L(x)).
$$
对 $z>0$ 有
$$
z+\frac z{z^2+2}<R(z)<z+\frac{z^2+3}{z^3+5z}.
$$
可令 $I_n=\int_0^\infty t^n e^{-zt-t^2/2}\,dt$，则 $I_0=1/R(z), I_1=1-zI_0$，分部积分有 $I_{n+1}=nI_{n-1}-zI_n$。用 $I_3,I_4>0$ 即得两侧。

在 $a\le x\le b$，有 $22x/25\le a\le x$，$\sqrt2<v\le\sqrt3 x$，用 $z/(z^2+2)$ 在 $z>\sqrt2$ 递减，
$$
L(x)>y:=\frac{48}{25}x+\frac{x}{3x^2+2},\qquad
\sqrt2<y\le2x,\qquad
R(L(x))>y+\frac{x}{2x^2+1}.
$$
最后一个下界严格大于 $12R(x)/7$。确实令 $u=x^2$，使用 $R(x)$ 的上界后所需之差除以 $x$ 为
$$
\frac{48}{25}+\frac1{3u+2}+\frac1{2u+1}
-\frac{12}{7}\left(1+\frac{u+3}{u(u+5)}\right)
=\frac{216u^4+407u^3-1268u^2-3915u-1800}
{175u(u+5)(2u+1)(3u+2)}.
$$
分子按 $h=u-7/2\ge0$ 展开是
$216h^4+3431h^3+(37763/2)h^2+(156841/4)h+150625/8>0$。于是
$$
\frac{J(b,a)}{J(a,a)}
<\exp\left(-\frac{12}7\int_a^bR(x)\,dx\right)
=(2/3)^{12/7}<1/2 ,
$$
最后用 $2^{19}<3^{12}$。这只排除了把 (1) 的每一项都证成非正的方案。

## 4　对 5% 的独立积分

取 $\alpha=1/20$，$c=G^{-1}(\alpha/3)$，则 $c/2<a<b<c$。按同号的两项和整体符号分成六块，再对同号两项按绝对值排序，写它们为 $x\ge y\ge0$。余项的绝对值为 $x+y$，故接受要求 $x+y<c,\ x<b,\ y<a$。由于 $y\le(x+y)/2$，这里的最后一项自动满足。取 $M(x)=\min(x,c-x)$。直接积分得到
$$
1-F=12\int_0^b\phi(x)
\left[\bar\Phi(x/\sqrt3)-\bar\Phi((x+2M(x))/\sqrt3)\right]dx .
$$
[程序](../checks/certify_reverse_step.py) 在 $c/2$ 分段，对上式以及 $J$ 分别用 Acb 积分。$J$ 截到 16，余项以 $\bar\Phi(16)$ 向外扩张。用 python-flint 0.9.0 执行
~~~sh
# 从仓库根目录执行
cd statistics/gaussian-simes/notebook/checks
python3 guard.py -- python3 certify_reverse_step.py
~~~
[144 位和 224 位结果](../results/reverse-step-checks.txt) 的向外取整给出
$$
7.55669\cdot10^{-7}<\Delta_3<7.55670\cdot10^{-7},\qquad
0.04656412<F<0.04656413 .
$$
由 $\Delta_2=F-\alpha-\Delta_3$ 可见补偿大于第一步的增加。此处计算 $F$ 不依赖 143。
