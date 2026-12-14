# 490　固定门槛上的极限与原点质量

2026-12-14。解析证明草稿，待独立复核。使用 [489](489-early-late.md) 的 $R,w_i,G$，将系统序号写为 $n$，在求和中略去。令 $Z_i=\langle a_i,Y\rangle$，$a_i$ 为单位向量，$Y$ 为标准高斯。写 $T=-\log G,\ z=T^{-1}$，
$$
 H_n(t)=e^t\sum_i w_i\mathbf1_{\{|Z_i|\ge z(t)\}},\qquad
 F_n(1/h)=\Pr\{\sup_{t\ge0}H_n(t)\ge h\}.
$$
后式对 $h>1$ 由逐个非空子集检查，计数取闭门槛，最大值可达。

## 1　提取一条子列

每个系统用 $M_n=\sum_i w_i a_i a_i^\top$ 按特征值递减排列的正交特征基写坐标，再补零嵌入 $\ell^2$。令 $P_d$ 保留前 $d$ 个坐标。以下证明也允许别的坐标系，只需满足
$$
 \lim_{d\to\infty}\limsup_n
 \iint\langle (I-P_d)x,(I-P_d)y\rangle^2
          \,d\mu_n(x)d\mu_n(y)=0,\quad
 \mu_n=\sum_i w_i\delta_{a_i}. \tag{1}
$$
特征基下积分是第 $d$ 项以后特征值的平方和，至多 $1/(d+1)$，因为特征值合计为 1。

取 $\ell^2$ 闭单位球上的逐坐标收敛拓扑。该球是紧度量空间，因它是 $[-1,1]^{\mathbb N}$ 中由全部有限部分平方和不超过 1 定义的闭集。概率测度可取弱收敛子列 $\mu_n\Rightarrow\mu$。也可以在连续函数空间的可数稠密集上依次取子列，再用正线性泛函的测度表示。极限可给开单位球中的点正质量。所有系统使用同一列独立标准正态 $Y_1,Y_2,\ldots$。对 $x\in\ell^2$ 写 $X(x)=\sum_k x_kY_k$，按均方极限理解。在以下积分中可取部分和收敛处的逐点极限，其余取零。对每个固定 $x$ 级数几乎处处收敛，故也是联合可测的版本。

## 2　固定时间的收敛

对球内任意概率测度 $\nu$ 定义
$$
 B_\nu(t)=\int e^t\Pr_N\{|X(x)+\sqrt{1-\|x\|^2}\,N|\ge z(t)\}\,d\nu(x),
$$
其中 $N$ 是独立标准正态，概率只对 $N$ 取。若 $\|x\|=1$，被积函数为硬门槛计数。每个 $t\ge0$ 都有 $\mathbb E B_\nu(t)=1$，且 $B_{\mu_n}(t)=H_n(t)$。沿上述子列，对每个固定 $t$ 有
$$
 \boxed{\qquad H_n(t)\longrightarrow B_\mu(t)
                     \quad\text{在 } L^2\text{ 中}.\qquad}\tag{2}
$$

先只给定 $Y_1,\ldots,Y_d$。此时 $B_\nu(t)$ 的条件期望就是把 $x$ 换为 $P_dx$ 后的同一个公式，记为 $B_{\nu,d}(t)$。取相关系数 $r$ 的两个标准正态 $U,V$，令
$$
 k_t(r)=e^{2t}\Pr(|U|\ge z(t),|V|\ge z(t)).
$$
这是 $[-1,1]$ 上的连续函数，包括两个端点。用 $V=rU+\sqrt{1-r^2}\,N$ 和无原子的边际即可。两次积分使用相互独立的附加噪声，得到
$$
 \mathbb E|B_\nu(t)-B_{\nu,d}(t)|^2
 =\iint\big(k_t(\langle x,y\rangle)-k_t(\langle P_dx,P_dy\rangle)\big)
                 \,d\nu(x)d\nu(y).
$$
对 $\nu=\mu_n$，按 (1) 及一致连续性，先取 $n$ 的上极限再令 $d\to\infty$，右侧趋零。对 $\nu=\mu$ 用支配收敛即可。固定 $d$ 时，展开 $\mathbb E|B_{\mu_n,d}-B_{\mu,d}|^2$ 的三项都使用同一个有界连续核 $k_t(\langle P_dx,P_dy\rangle)$，由弱收敛得极限为零。三角不等式完成 (2)。

## 3　从相关矩阵读出极限的性质

同样用 (1)，对每个连续 $f:[-1,1]\to\mathbb R$，
$$
 \sum_{i,j}w_iw_j f(R_{ij})\longrightarrow
 \iint f(\langle x,y\rangle)\,d\mu(x)d\mu(y). \tag{3}
$$
若 $J_\theta(R)\to0$，则 $\|x\|^2\le\theta$ 对 $\mu$ 几乎处处成立。否则某个 $\{\|x\|^2>\theta+\epsilon\}$ 有正质量。用范数拓扑的可分性，可在其中选直径小于 $\sqrt\epsilon$ 的可测子集，质量仍正。范数球对逐坐标拓扑是 Borel 集。该子集内每对向量的内积都大于 $\theta+\epsilon/2$，与 (3) 矛盾。

定义 $L_n(x)=\int\langle x,y\rangle^2d\mu_n(y)$，$L(x)$ 同理用 $\mu$。若 $x_n\sim\mu_n,\ x\sim\mu$，有 $L_n(x_n)\Rightarrow L(x)$。先固定 $d$ 用 $P_d$ 截断两个向量，矩阵 $\int P_dy(P_dy)^\top d\mu_n(y)$ 逐项收敛，故截断形式在球上函数一致收敛，分布也收敛。截断误差的绝对值积分至多为 (1) 中积分平方根的两倍，极限侧同理。由此得证。

记 $\beta=\mu(\{0\})$。则
$$
 \lim_{c\downarrow0}\limsup_n\sum_{i:L_n(a_i)<c}w_i\le\beta,
 \qquad
 B_\mu(t)=\beta+(1-\beta)B_\nu(t),\quad
 \nu=\frac{\mu-\beta\delta_0}{1-\beta}\quad(\beta<1). \tag{4}
$$
第一式对闭集 $[0,c]$ 用分布收敛上界即可，因为 $L(x)=0$ 对 $\mu$ 几乎处处等价于 $x=0$。后一点也可直接证明。若非零且 $L(x)=0$ 的点有正质量，取其中范数有固定正下界的一批，再如上选一个正质量小直径子集，内积平方有正下界，矛盾。第二式用 $x=0$ 时被积函数恒为 1。
