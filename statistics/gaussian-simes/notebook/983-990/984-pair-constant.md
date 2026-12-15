# 984　两项余量中的常数 $4\log 2$

2026-12-15。解析证明草稿，待独立复核。沿用 [983](983-exterior-window.md)。本组为中心高斯，边际方差为 1，$p_i=G(|Z_i|)$，其中
$$
 G(x)=2\bar\Phi(x),\quad g(x)=2\phi(x),\quad z_s=G^{-1}(s),\quad a=z_t.
$$
研究 $\alpha\to0$ 的任意序列，故 $t\le\alpha\to0$、$a\to\infty$。组大小至多 $d$，各 $u_i\ge\eta>0$，可取子列使它们收敛。以下 $c,C$ 表示可随固定参数而变的正数。

## 1　给定外部

在本组只保留 $i,j$。记 $u=u_i,v=u_j$，$U=Q(tu), W=Q(t(u+v))$，$r=|\rho_{ij}|$，$\sigma=\sqrt{1-r^2}$。若 $r<1$，定义
$$
 f(x)=\Pr(|rx+\sigma N|\ge z_W),\qquad N\sim N(0,1).
$$
设 $D_i$ 为质量 $tu$ 减去只保留此对时第 $i$ 项的条件期望份额。强制 $i$ 后，最大总质量在 $p_j\le W$ 时为 $W$，其余为 $U$。按 $p_i$ 积分得
$$
 D_i=tu\int_0^1[f(z_{sU})-f(z_{sW})]\,ds,\qquad
 f'(x)=\frac r\sigma\left[\phi\left(\frac{z_W-rx}{\sigma}\right)
                    -\phi\left(\frac{z_W+rx}{\sigma}\right)\right]. \tag{1}
$$
所以对任何外部配置 $D_i\ge0$。$D_j$ 交换两项。$r=1$ 时合并后总余量为 0。

以下正下界均只需在 [983 式 (3)](983-exterior-window.md) 的事件 $\mathcal E$ 上证明。那里 $U/t=u+o(1), W/t=u+v+o(1)$。对任意固定 $0<\delta<1$ 及 $s\in[\delta,1]$，由正态尾比，
$$
 z_{sU}, z_{sW}, z_W=a+O_\delta(1/a),\qquad
 a(z_{sU}-z_{sW})=\log((u+v)/u)+o(1). \tag{2}
$$
确切地说，$G(a+y/a)/t\to e^{-y}$ 在有界 $y$ 上一致，因为 $x<g(x)/G(x)<x+1/x$ 对 $x>0$ 成立。取反函数即可。上述两侧界由分部积分得到。

## 2　$r\to0$

对非零 $r$ 及 (2) 两端点间的 $x$，
$$
 f'(x)=\frac{2r}{\sigma}\phi(z_W)
  \exp\left[-\frac{r^2(z_W^2+x^2)}{2\sigma^2}\right]
  \sinh\left(\frac{r z_W x}{\sigma^2}\right)
 \ \ge\ (1-o(1))r^2a^3 t(u+v). \tag{3}
$$
为验证末步，记双曲正弦的自变量为 $y$。若 $y$ 有界，指数损失为 $O(ry)=o(1)$，且 $\sinh(y)\ge y$。若 $y\to\infty$，则 $\exp(-O(ry))\sinh(y)/y\to\infty$。对任意子列再取这两类子列，得到一致下界。其余因子用 $2\phi(z_W)=(1+o(1))aW$。当 $r=0$ 时左右同时为零。

在 (1) 只取 $[\delta,1]$，代入 (2)、(3)，两方向相加，先令 $\alpha\to0$ 再令 $\delta\downarrow0$。得到
$$
 D_i+D_j\ \ge\ (1-o(1))t^2 a^2 r^2
       (u+v)\left[u\log\frac{u+v}{u}+v\log\frac{u+v}{v}\right]
 \ \ge\ (4\log 2-o(1))t^2 a^2 uv r^2 . \tag{4}
$$
这里的渐近下界表示沿任意所述序列的下极限，外部在 $\mathcal E$ 中任取。最后一步取 $p=u/(u+v), y=2p-1$，令 $H(p)=-p\log p-(1-p)\log(1-p)$。展开后
$$
 \log 2-H(p)=\sum_{k\ge1}\frac{y^{2k}}{(2k-1)2k}
       \le y^2\log 2 .
$$
系数和由 $y\uparrow1$ 得到。这就给出 $H(p)\ge4p(1-p)\log 2$。

## 3　$r$ 有正下界，且 $a\sigma\to\infty$

令 $b=a\sqrt{(1-r)/(1+r)}$。在 (2) 取 $\delta=1/2$，第一项密度的自变量为 $b+O(1/(a\sigma))$，因 $b=a\sigma/(1+r)$，平方误差为 $O(1)$。第二项密度与第一项之比是 $\exp(-2rz_W x/\sigma^2)=o(1)$。于是 (1) 给出
$$
          D_i+D_j\ \ge\ c\,t\,\frac{\phi(b)}{a\sigma}. \tag{5}
$$
右侧与 $t^2a^2$ 之比趋于无穷，因为 $a^2-b^2=2ra^2/(1+r)$，而 $t\asymp\phi(a)/a$。这包括相关趋于 1 但 $a\sigma\to\infty$ 的序列。

## 4　常数不可提高

取单独一个等权二元组，$t=\alpha$，$r=t$。记 $J(x,y)=\Pr(p_i\le x,p_j\le y)$，$K(x)=z_xg(z_x)$。在 $r=0$ 处将二元高斯密度展开得
$$
       J(x,y)=xy+\frac{r^2}{2} K(x)K(y)+O(r^4).
$$
奇数阶因对称性消失。二阶导数在零处为 $(X^2-1)(Y^2-1)$ 乘独立密度，积分给出 $K(x)K(y)$。在 $|r|\le1/2$ 上四阶导数的绝对值被固定多项式乘高斯衰减所控制，故余项对区域一致。拒绝概率 $F$ 满足
$$
        t-F=2J(t/2,t)-J(t,t)
             =\frac{r^2}{2}K(t)\,[2K(t/2)-K(t)]+O(r^4).
$$
又 $K(t)/(ta^2)\to1$，$K'(s)=z_s^2-1$，由 (2) 的尾比可知
$$
 \frac{2K(t/2)-K(t)}{t}
 =\frac1t\int_0^t(z_{s/2}^2-z_s^2)\,ds\ \longrightarrow\ 2\log 2 .
$$
被积式趋于 $2\log 2$ 且由 $g(x)/G(x)\ge x$ 得它不超过此数。因 $r=t$，余项除以 $t^2a^2r^2$ 后趋零。故
$$
        \frac{t-F}{t^2a^2(1/4)\,r^2\sqrt{1-r^2}}\ \longrightarrow\ 4\log 2 . \tag{6}
$$
这说明若能把 (4) 推广到任意固定组大小，则同一归一化下的统一渐近常数已经最优。
