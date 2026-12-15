# 706　只对指定的子空间缩小高斯样本

2026-12-15。解析证明草稿待独立复核。使用 [705](705-close-cut.md) 的 $u,v,d,L,h,E,e,X,Z$。固定整数 $k\ge4$，写 $\theta=1/\sqrt k$。输出在 $E$ 中的坐标取为
$$
 \widetilde Y_E=x u+\theta(e-Xu)+g,\quad
 1\le x\le 3/2,\qquad g\in E\cap u^\perp,\quad \|g\|\le d^{-2}.
 \tag{1}
$$
$x$ 按标准正态限制到所列区间后归一化，$g$ 独立，按 $E\cap u^\perp$ 中标准正态在中心 $\theta(e-Xu)$ 的半径 $d^{-2}$ 球内条件化后减去该中心。正交补上先给定 [705 式 (3)](705-close-cut.md) 的一个合格输入，取
$$
 \widetilde Y_{E^\perp}=\theta Y_{E^\perp}+\sqrt{1-\theta^2}\,Y'_{E^\perp},
$$
其中撇号为独立副本。其余新增变量也相互独立。以下条件概率与期望给定这个输入。取 $U$ 均匀于 $[1,2]$，置
$$
 \Delta=\theta c_1 h/8,\quad
 \widetilde z=x-\theta(X-Z)+\Delta U,\qquad
 \widetilde t=G(\widetilde z).
$$
$c_1$ 来自 [705 式 (1)](705-close-cut.md)。注意 $\widetilde z$ 的定义只需固定的 $X,Z$ 及输出端的变量。

## 1　切点和单个方向的位置

对充分大的 $d$，输出中两端点满足
$$
 G(|\widetilde Z_u|)<\widetilde t<G(|\widetilde Z_v|),\qquad
 1/2\le\widetilde z\le2 .
$$
事实上 $\widetilde Z_u=x$，而
$$
 \widetilde Z_v=x-\theta(X-Z)+(1-\rho)(\theta X-x)+\langle v,g\rangle .
$$
末两项之和绝对值至多 $C\sigma^2\sqrt L+d^{-2}=o(\Delta)$。又 $X-Z\ge c_1 h$，故三者顺序如上。给定输出数据后，对 $U$ 平均的切点密度至多 $C/\Delta$。

对方向 $w$，可以改号使 $b=\langle u,w\rangle\ge0$。写
$$
 r=d_u(w)=\sqrt{1-b^2},\qquad s=\sqrt{1-\|P_E w\|^2},
$$
其中 $P_E$ 是正交投影，故 $s\le r$。对该方向积分时，私有正态使用 $\theta N+\sqrt{1-\theta^2}N'$。于是
$$
 \widetilde Z_w=\theta Z_w-(\theta X-x)b+\langle w,g\rangle+\varepsilon_w,
 \qquad
 \varepsilon_w\sim N(0,(1-\theta^2)s^2) . \tag{2}
$$
给定原输入及 $N$ 后，误差与 $x,g,U$ 独立。这里不要求不同方向的误差相互独立。$Z_w$ 改号后双侧 p 值不变。

## 2　控制靠近零的 p 值

对输出条件测度 $\widetilde\nu$，记
$$
 L_-=\int y^{-1/2}\,d\widetilde\nu(y),\qquad
 L_+(\widetilde t)=\int_{(\widetilde t,1]}(y-\widetilde t)^{-1/2}\,d\widetilde\nu(y).
$$
当 $\theta$ 为固定的充分小常数，充分大 $d$ 时，
$$
 \mathbb E[L_-\mid Y_{E^\perp}]\le d^{1/4}. \tag{3}
$$
事实上 $G(|z|)^{-1/2}\le C e^{3z^2/8}$。对 (2) 中方差不超过 1 的误差取正态积分，条件均值为 $a$ 时相应期望至多 $2C e^{3a^2/2}$。由 (1)，后者至多
$C' \exp(C_4\theta^2 Z_w^2+C_4\theta^2 X^2)$。取 $C_4\theta^2\le s_0$ 且 $C_4\theta^2 C_1^2<1/16$，用 [705 式 (2)](705-close-cut.md) 即得 (3)。

## 3　控制远离中心直线或者噪声较大的方向

对 $L_+(\widetilde t)$ 中单个方向的贡献，设 $\widetilde z>|\widetilde Z_w|$。此时输出 p 值与 $\widetilde t$ 的差至少 $2\phi(2)(\widetilde z-|\widetilde Z_w|)$。有三种可分别取用的上界。

* 仅对 $U$ 平均，至多 $C/\sqrt\Delta$。
* 若 $s>0$，由 (2) 中误差密度至多 $C/s$，分位数差在 $(0,s]$ 及其余部分分开积分，得到 $C/\sqrt s$。
* 若 $r>0$，固定所有其他变量只对 $x$ 平均。在 $\widetilde Z_w\ge0$ 和 $\widetilde Z_w<0$ 时，分位数差分别为斜率 $1-b$ 和 $1+b$ 的仿射函数。因 $x$ 有界密度且取值区间固定，积分至多 $C/\sqrt{1-b}\le C'/r$。仅负号的部分有上界 $C'$，即使 $r=0$ 也成立。

这三种界使用的常数可对所有 $k\ge4$ 一致选取。$\Delta$ 自身仍依赖 $k$。
