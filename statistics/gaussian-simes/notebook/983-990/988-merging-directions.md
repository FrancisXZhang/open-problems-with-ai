# 988　合并几乎重合的方向并保留一阶损失

2026-12-15。解析证明草稿，待独立复核。续 [987](987-extreme-directions.md)，现在每对的 $a\theta_{ij}$ 都趋于零或无穷。等价类 $C$ 内 $a\theta_{ij}\to0$，不同类则趋于无穷。令
$$
       \Delta_C=\max_{i,j\in C}a\theta_{ij},\qquad
       \Delta=\max_C\Delta_C\to0.
$$
在每个类选一个代表，把同类各项的 p 值换成代表的 p 值。记新份额为 $H^*(A)$，质量、标签、外部数据均不变。以下证明对充分靠后的序列项，
$$
              \mathbb E H^*(B)-\mathbb E H_B\ge c\,t\Delta . \tag{1}
$$
若 $\Delta=0$，就是逐点相等。其余估计可限于 $\Delta>0$ 的子列。

## 1　改变门槛判定的代价

若两方向夹角为 $\theta>0$，调号后以弧长参数连接它们，投影写为 $X_s=X\cos s+Y\sin s$，其中 $X,Y$ 独立标准正态，$0\le s\le\theta$。令 $A_b$ 表示两端的 p 值对门槛 $b$ 作出不同判定。则
$$
                  \Pr(A_b)\le C\theta g(z_b). \tag{2}
$$
若另一个坐标 $Z_j$ 与弧上每个投影的相关绝对值都严格小于 1，还有
$$
 \Pr(A_b,\ p_j\le l)
 \le C\theta g(z_b)
       \sup_{s,\pm}\Pr(|Z_j|\ge z_l\mid X_s=\pm z_b)^{1/2}. \tag{3}
$$
将 $\mathbf1_{\{|x|\ge z_b\}}$ 换为在 $[z_b,z_b+\delta]$ 上随 $|x|$ 从 0 线性增至 1 的函数。沿弧积分其导数的绝对值，取期望。因 $X_s'$ 与 $X_s$ 独立且标准正态，条件于 $X_s$ 后 Cauchy–Schwarz 给出的附加因子至多为 (3) 中相应概率的平方根。先对固定系统让 $\delta\downarrow0$。条件尾概率在所用端点连续，积分受有界密度控制，端点相等的事件概率为零。这给出两式，无须其他坐标具有联合密度。$\theta=0$ 时两端相同。

对同类项到代表的弧以及 $\eta t\le b\le q=Q(t)$，有 $g(z_b)\le C a b$。若 $b,l\in[\eta t,2t]$ 且 $j$ 在另一类，则 (3) 中的上确界趋零。事实上沿弧到该方向的夹角 $\psi$ 一致满足 $a\psi\to\infty$，而
$$
 \frac{z_l-|\cos\psi|z_b}{\sin\psi}
                 \ge c a\sin\psi-\frac{C}{a\sin\psi}\ \longrightarrow\ \infty .
$$
所以 (3) 为 $o(t\Delta)$。这一步的顺序是先取每个系统内的端点极限，再沿原序列取极限。

## 2　外部异常与同时活跃的两个类

在 [983](983-exterior-window.md) 的 $\mathcal E^c$ 上，若 $H^*(B)$ 与 $H_B$ 不同，则至少有一次 (2) 的过线变化，门槛为某个非空 $S\subseteq B$ 的 $Q(h(S))$。每个份额至多为 $M$。给定外部并求和，得到
$$
 \mathbb E\big[|H^*(B)-H_B|\mathbf1_{\mathcal E^c}\big]
       \le C\Delta\,\mathbb E[qM\mathbf1_{\mathcal E^c}]=o(t\Delta).
$$
在 $\mathcal E$ 上，若类 $C$ 中原有一项 $p_i\le q$，称它活跃。代表来自原类，因此不活跃的类在替换后仍不活跃。当至多一个类活跃时，两模型各自的总份额都等于各类单独保留时份额之和。若至少两个类活跃，下面差式要非零，必有某次 (2) 的过线变化且另一类中有某个 $p_j\le q$。所有相关门槛都在 $[\eta t,2t]$。对有限多个选择用 (3) 并利用份额有界，得
$$
 \mathbb E_B\left|H^*(B)-H_B
          -\sum_C[H^*(C)-H(C)]\right|=o(t\Delta)
                             \quad\text{在 }\mathcal E\text{ 上}. \tag{4}
$$

## 3　一个类单独出现时的损失

仍在 $\mathcal E$ 上，写 $w=Q(h(C))$。合并后的条件期望为 $h(C)$。原模型若全类过 $w$，则份额是 $h(C)/w$。若 $\Delta_C>0$，取夹角最大的 $i,j$，记 $\theta=\Delta_C/a,\ s=\sin\theta,\ r=\cos\theta$。有
$$
          \Pr(p_i\le w,\ p_j>w)\ge c\,t\Delta_C. \tag{5}
$$
调号后条件于 $Z_i=x\in[z_w,z_w+s]$，另一项的均值 $rx\le z_w+s$ 且非负，标准差 $s$。所以其落入 $(-z_w,z_w)$ 的条件概率至少为 $\Phi(-1)-\Phi(-z_w/s)$，最终有正下界。积分区间的概率至少为 $s\phi(z_w+s)\ge c\,t\Delta_C$，因为 $z_w=a+O(1/a)$ 且 $as\to0$。

若有入选项却未全选，则某项 $p_k\le w-\eta t$，另有 $p_l>w$。这是因为丢掉至少一项，$Q$ 的降幅至少是被丢掉的质量。对任意这样的不同 $k,l$，若两方向重合则该事件不可能。其余设 $\tilde r=|\rho_{kl}|,\ \tilde s=\sqrt{1-\tilde r^2}$，$y=z_{w-\eta t}, z=z_w$。因类中至少两项，$w-\eta t\ge\eta t$，且 $y-z\ge c/a$。于是
$$
 \begin{aligned}
 \Pr(p_k\le w-\eta t,\ p_l>w)
 &\le\int_y^\infty g(x)\bar\Phi((\tilde r x-z)/\tilde s)\,dx\\
 &\le g(y)\frac{\tilde s}{\tilde r}
          \int_{(\tilde r y-z)/\tilde s}^{\infty}\bar\Phi(v)\,dv=o(t\Delta_C).
 \end{aligned}
$$
积分下限至少 $c/\Delta_C-C\Delta_C\to\infty$，而 $g(y)\tilde s=O(t\Delta_C)$。所有估计对 $\mathcal E$ 内配置一致。由于 $h(C)/w$ 有正下界，(5) 减去这些部分入选事件的上界，给出 $\mathbb E_B[H^*(C)-H(C)]\ge c t\Delta_C$。若 $\Delta_C=0$，逐点取等号。代回 (4)，用 $\Pr(\mathcal E)\to1$ 及第 2 节的异常事件估计，得到 (1)。

## 4　合并后余量的归一化

定义
$$
       V_B=\sum_{i<j\in B} u_i u_j\rho_{ij}^2\sqrt{1-\rho_{ij}^2}.
$$
合并后用各类总权重与代表间相关计算 $V_B^*$。因为 $f(\theta)=\cos^2\theta\sin\theta$ 在 $[0,\pi/2]$ 上导数有界且 $f(0)=0$，三角不等式给出
$$
                |V_B-V_B^*|\le C\Delta/a .
$$
故归一化尺度 $t^2a^2 V_B$ 改变至多 $Ct^2a\Delta=o(t\Delta)$。这比 (1) 给出的补偿小，即使 $\Delta$ 本身趋零极快也足够。
