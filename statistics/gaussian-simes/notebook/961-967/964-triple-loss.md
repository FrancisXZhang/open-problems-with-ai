# 964　用折叠正态的概率差估计任意弱边

2026-12-15。解析证明草稿，待独立复核。记号见 [963](963-triple-gains.md)。全非正模型和全正模型的强边只需处理 $l=z$ 的损失。全正模型的弱边要同时估计 $l=z$ 及 $l=y$。第一类全正模型无须本篇。

## 1　对任何依赖绝对值的权函数

若 $N$ 为标准正态，令 $P_m$ 为 $|m+\tau N|$ 的分布，$\tau>0$。对 $m_2\ge m_1\ge0$，两密度之比 $dP_{m_2}/dP_{m_1}$ 在非负半轴递增，因为除常数外该比为
$$
      \cosh(m_2 w/\tau^2)/\cosh(m_1 w/\tau^2).
$$
其对数导数非负。故两密度的差至多从负到正变号一次。对任意 $0\le J\le J_*$，两期望差的绝对值不超过 $J_*$ 乘以两分布在半轴 $[q,\infty)$ 上的最大概率差。这是把正差部分或负差部分分别用 $J_*$ 估计。

对任意 $q\ge0$，上尾概率对 $m^2$ 的导数在 $m>0$ 时为
$$
       \frac{\phi((q-m)/\tau)-\phi((q+m)/\tau)}{2m\tau}
                                      \le\phi(1)/\tau^2 .
$$
用的是 $\sup|\phi'|=\phi(1)$。零处用连续性。对 [963 式 (1)](963-triple-gains.md) 的两个均值取绝对值，平方之差的绝对值为 $4|ce|xl$。写
$$
            D_*=\frac{|ce|}{\tau^2}
                =\frac{|(s-rb)(b-rs)|}{(1-r^2)\Delta}.
$$
由 $f_+\ge f_-$，括号中的两项之差至少为
$$
     -f_-(x,l)\,J_*\,\min(1,4\phi(1)D_* xl).
$$
无论 $l=y$ 还是 $l=z$，都可以取 $J_*=A_u(x)-A_{G(l)}(x)$。这里用到 $J_l$ 是第三项绝对值的函数，允许其中带有区间指示量。

## 2　从正态积分得到对数项

在 $x\ge l\ge a$ 上，
$$
 f_-(x,l)\le\frac{\phi(l)}{\sigma}\exp(-a^2r/(1-r)),\qquad
 \frac{\lambda(l)}{\lambda(x)}\min(1,4\phi(1)D_*xl)
             \le l^2\min(0.264,1.162D_*).
$$
第二式的第一种上界用 $\lambda$ 递增和 $1/a^2<0.264$。另一种用 $x/\lambda(x)\le1,\ \lambda(l)/l\le6/5$ 及 $4\phi(1)(6/5)<1.162$。这里 $\lambda'=\lambda(\lambda-x)>0$。

令 $p=G(x)/G(l)$，则 $-dx=dp/(p\lambda(x))$，且
$$
       \int_0^1 \left[\min(1,pG(l)/u)-p\right]\frac{dp}p
                                     =\log(G(l)/u).
$$
因此该部分在 [963 式 (1)](963-triple-gains.md) 中的贡献至少为
$$
   -\frac{r}{2\sigma}e^{-a^2r/(1-r)}
           \min(0.264,1.162D_*)\ G(l)l^2\log(G(l)/u).
$$
这里 $\phi(l)=G(l)\lambda(l)/2$。对外部系统取期望，使用 [961 式 (1)](961-forced-moments.md)。定义
$$
 \mathcal C_\gamma(r,Q)=\frac{\gamma r}{\sqrt{1-r^2}}
                         e^{-a^2r/(1-r)}\min(0.264,1.162Q).
$$
于是每个方向可以扣除的损失上界为
$$
       t z_*^2\mathcal C_\gamma(r,D_*),\qquad
       \gamma=\begin{cases}
          2.16&\text{只估计 }l=z,\\
          3.71&\text{同时估计 }l=z,y .
       \end{cases} \tag{1}
$$
因为 $4.32/2=2.16,\ (4.32+3.10)/2=3.71$。当 $r=0$ 直接用零损失。这里先证明正定情形，[966](966-full-cube.md) 再用连续性包含奇异阵。
