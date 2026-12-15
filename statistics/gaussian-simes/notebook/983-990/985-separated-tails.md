# 985　分离的方向，三项以上的项怎样随外部门槛变化

2026-12-15。解析证明草稿，待独立复核。沿用 [983](983-exterior-window.md)、[984](984-pair-constant.md) 的模型与记号。组大小固定在 $2$ 至 $d$，$u_i\ge\eta>0$。令 $r=\max_{i\ne j\in B}|\rho_{ij}|,\ \sigma=\sqrt{1-r^2}$。研究 $\alpha\to0$ 且 $a\sigma\to\infty$ 的序列，其中 $a=z_t$。

## 1　有限差分及其支集

以组外数据为条件，写
$$
 L_S=\sum_{A\subseteq S}(-1)^{|S|-|A|}H(A),\qquad H_B=\sum_{S\subseteq B} L_S .
$$
单项之和的期望为 $t$。二项差分的期望为 [984 式 (1)](984-pair-constant.md) 两方向余量之和的负数。设 $|S|\ge3$。在独立均匀分布下 $\mathbb E_B L_S=0$，因为 $\mathbb E_B H(A)=h(A)$ 是可加的。原组的 $L_S$ 只在
$$
                     p_i\le q\quad(i\in S)
$$
上可能非零，$q=Q(t)$。否则删去过不了门槛的项不改变任何 $H(A)$。以下给出两条**逐点绝对值上界**。常数 $C$ 可依赖 $d,\eta$。

* 若 $D=q-q_0<q/2$，令 $E$ 表示 $S$ 全体过 $q$，$E'$ 表示 $E$ 且至少有一项在 $(q_0,q]$。则
$$
             |L_S|\le C\frac tq\left(\frac Dq\mathbf1_E+\mathbf1_{E'}\right). \tag{1}
$$
每项 $H(A)\le 2t/q$。在 $E\setminus E'$ 上，每个 $A$ 都能全选，故 $H(A)=h(A)/Q(h(A))$ 对非空 $A$ 成立。减去可加量 $h(A)/q$ 后误差至多 $2tD/q^2$。可加量在差分中消失。

* 若 $D\ge q/2$，有
$$
 |L_S|\le C\sum_{\varnothing\ne J\subseteq S}
           \frac{t}{x_J}\mathbf1_{\{p_{i(J)}\le x_J\}}\mathbf1_E,
 \qquad x_J=Q(h(J)),\quad i(J)\in J . \tag{2}
$$
对每个 $J$ 固定任选一个 $i(J)$。若 $H(A)$ 对应的入选集合为 $J$，则其份额至多 $t/x_J$ 且该项过线。注意 $\eta t\le x_J\le q$。大跳跃时不能一律用 $t/q$ 控制份额。

## 2　三元高斯的两个尾部界

本节以下假设 $r\ge r_*>0$。取 $S$ 中任意三个不同坐标，记
$$
 \gamma=\frac1{1+2r},\qquad \beta=3\gamma,\qquad
 z=z_q,\qquad P(q)=G(\sqrt\beta\,z).
$$
对 $0<x\le q$ 以及 $0<D<q/2$，有
$$
 \begin{aligned}
 \Pr(p_1\le x,\ p_2,p_3\le q)&\le C (x/q)^\gamma P(q),\\
 \Pr(q-D<p_1\le q,\ p_2,p_3\le q)&\le C(D/q) P(q).
 \end{aligned} \tag{3}
$$
常数可依赖 $r_*$，取 $\alpha$ 充分小使 $z\ge1$。为证明它，枚举八种符号并调号使三个变量 $Y_j$ 都要超过 $z$，记 $V=Y_1+Y_2+Y_3$。以 $\exp(\lambda V-\lambda^2\operatorname{Var}(V)/2)$ 倾斜高斯概率，$\lambda=\gamma z$。新分布的协方差不变，均值为 $\lambda\operatorname{Cov}(Y,V)$，直接用矩母函数即可验证，允许奇异。因 $\operatorname{Var}(V)\le 3(1+2r)$、第一项新均值至多 $z$，换回原概率并略去另两项非正的指数后，上界为
$$
 e^{-\beta z^2/2}\int_{\mathcal J} e^{-\gamma z s}\phi(s)\,ds .
$$
这里 $s=Y_1-z$，第一行 $\mathcal J=[z_x-z,\infty)$，第二行 $\mathcal J=[0,z_{q-D}-z)$。第二个区间长度至多 $2D/(qz)$，用 $g/G\ge z$ 积分即可。对第一行写 $h=z_x-z\ge0$，积分至多 $Cz^{-1}\exp(-\gamma zh-h^2/2)$。由正态尾部上下界，
$$
 \frac{x}{q}\ge c\,\frac z{z+h}\,e^{-zh-h^2/2},\qquad
 (1+h/z)^\gamma e^{-(1-\gamma)h^2/2}\le C ,
$$
因为 $\gamma\le(1+2r_*)^{-1}<1$。再用 $P(q)\asymp z^{-1}e^{-\beta z^2/2}$，得 (3)。

## 3　只消耗外部增量的一阶矩

在 (1) 对 $E'$ 按落在窗口中的坐标求和，对该坐标和另两项用 (3)。在 (2) 对 $i(J)$ 和另两项用第一行。因此两种情形统一给出
$$
 \mathbb E_B|L_S|\le C\frac tq\frac Dq
              \left(\frac qt\right)^{1-\gamma}P(q). \tag{4}
$$
这里 $D\ge q/2$ 时可补入 $2D/q$，小窗口时可补入 $(q/t)^{1-\gamma}\ge1$。

令 $\beta'=\min(3\gamma,1+\gamma)$。用 $\beta'$ 替换 $\beta$ 只增大右侧。对 $1\le b\le3$，
$$
 G(\sqrt b\,z_q)\le(q/t)^b G(\sqrt b\,a)\quad(t\le q\le\alpha).
$$
确实，左边对 $q$ 的对数弹性为 $\sqrt b\,\lambda(\sqrt b\,z_q)/\lambda(z_q)\le b$，此处 $\lambda(x)=g(x)/G(x)$。因为 $\lambda'=\lambda(\lambda-x)$ 且 $\lambda<x+1/x$，所以 $\lambda(x)/x$ 递减。故 (4) 至多为
$$
 C (D/t)(q/t)^{\beta'-1-\gamma}G(\sqrt{\beta'}\,a)
                   \le C(D/t)G(\sqrt{\beta'}\,a).
$$
由 [983 式 (2)](983-exterior-window.md) 得
$$
             \mathbb E|L_S|\le C G(\sqrt{\beta'}\,a). \tag{5}
$$

## 4　与最强一对比较

取达到 $r$ 的一对。由 [984 式 (5)](984-pair-constant.md)，在 $\mathcal E$ 上的余量至少为 $c t\phi(a\sqrt{(1-r)/(1+r)})/(a\sigma)$。其他外部配置的二项余量也非负。由
$$
 3\gamma-\frac2{1+r}=\frac{1-r}{(1+2r)(1+r)},\qquad
 1+\gamma-\frac2{1+r}=\frac{2r^2}{(1+2r)(1+r)}
$$
知 $\beta'-2/(1+r)\ge c_{r_*}\sigma^2$。故 (5) 与该下界之比至多
$$
               C a\sigma\exp(-c_{r_*}a^2\sigma^2)=o(1).
$$
因差分项数有界且 $\Pr(\mathcal E)\to1$，得到
$$
                  \frac{t-\mathbb E H_B}{t^2a^2}\longrightarrow+\infty. \tag{6}
$$
这个估计允许 $r\to1$，只要求 $a\sigma\to\infty$。下一篇处理 $r\to0$ 时绝对值界无法保留的二次小量。
