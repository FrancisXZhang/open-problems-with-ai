# 749　用一对变量控制任意权重星形模型的新增概率

2026-12-15。解析证明草稿，待独立复核。沿用 [748](748-small-level-insertion.md)，取 $r_j$ 最大，$X=X_j,\ p=G(|X|),\ t=t_j,\ b=t+s$。记 $r=r_j,\ \sigma=\sqrt{1-r^2}$，于是 $Y=rX+\sigma Z$，$Z$ 是与 $X$ 独立的标准正态，但可以和所有其他旧项相关。$\sigma=0$ 时可任取独立 $Z$。撇号表示只使用 $j$ 之外的旧项。令
$$
 B=\Pr(t<p\le b,\ p_*\le b)+\Pr(p>b,\ p_*\le s).
$$
这是只有 $X,Y$ 时，增加 $Y$ 带来的拒绝概率。

## 1　结论

对 $0<\alpha\le G(4)$，无论项数、质量比、相关和噪声方差如何，存在绝对常数 $C$ 使
$$
 \boxed{\quad
 F-T\le B-\Pr((A')^c,p>b,p_*\le s)+C s\alpha^{\eta_0},
 \qquad \eta_0=(1-1/\sqrt2)^2/128 .
 \quad} \tag{1}
$$
特别地 $F\le\alpha+Cs\alpha^{\eta_0}$。这是相对于新增质量的单侧逼近，误差有正号。若二元余量与显式扣除项之和大于误差，才由此得到严格符号。

写 $C_2(u,v)=\Pr(p\le u,p_*\le v)$，则
$$
 s-B=C_2(t,b)+C_2(s,b)-C_2(b,b)\ge0 . \tag{2}
$$
用到这对 p 值的交换对称性。给定 $p=x$，$p_*\le b$ 的概率关于 $x$ 不增，因为正态偏移的绝对值上尾随偏移绝对值不减。于是对 $0<u<b$ 有 $C_2(u,b)\ge(u/b) C_2(b,b)$。当 $0<r<1$ 时严格，$r=1$ 时复制合并，$r=0$ 时独立。

## 2　拆分新增事件

写 $U=Q'_t,\ V=Q'_s,\ W=Q'_b,\ L=T-t$。在 $A'$ 上旧表接受要求 $p>U$。强制新增项后，若 $p\le W$，则 $j$ 入选且新门槛为 $W$，否则门槛为 $V$。所以
$$
 F-T=\Pr(A',U<p\le W,p_*\le W)
     +\Pr(A',p>W,p_*\le V). \tag{3}
$$
第二项用 $W\ge b$ 和 748 式 (3)，至多为
$\Pr(A',p>b,p_*\le s)+Cs\alpha^{\eta_0}$。要估计第一项，需要比较一个长度约为 $s$、端点随机的区间。这一步只用 $X$ 独立于其余变量，允许 $W$ 与 $Z$ 相关。

## 3　挪动区间，保留其长度

有 $W-U\ge s$，且由 [746 式 (1)](746-forced-membership.md)，
$$
 \mathbb E[\mathbf1_{A'}(W-U-s)]=sL,\qquad
 \mathbb E[\mathbf1_{A'}(W-b)]=bL.
$$
因此去掉 $(U,W-s]$ 至多损失 $sL$。再取 $\epsilon=\sqrt{\alpha}$，去掉 $W>(1+\epsilon)b$ 的样本，在保留的长度 $s$ 内至多损失 $sL/\epsilon$。这是先给定除 $X$ 外的全部变量，再用 $p$ 的均匀性。

剩下对 $p=W-a$，$0<a<s$ 积分。$X$ 的符号可吸收到 $Z$ 中，记 $\widetilde Z=\operatorname{sign}(X)Z$，它的无条件分布仍是标准正态，且与 $p$ 独立。先设 $\sigma>0$。正向过线要求
$$
 \widetilde Z\ge H(W,a),\qquad
 H(w,a)=\frac{z_w-rz_{w-a}}{\sigma}.
$$
$z_w$ 在 $(0,1)$ 上递减且凸，故 $z_{w-a}-z_w$ 随 $w$ 不增。因此
$$
 H(W,a)\ge H(b,a)-\frac{1-r}{\sigma}(z_b-z_W)
             \ge H(b,a)-\epsilon . \tag{4}
$$
末步由 $(1-r)/\sigma\le1$ 和
$z_b-z_W\le\log(W/b)/z_W\le\epsilon$。负向过线要求
$\widetilde Z\le-(z_W+r z_{W-a})/\sigma\le-z_\alpha$，概率至多 $\alpha/2$。

现在去掉 $A'$ 和 $W$ 的限制，正向只使用 (4) 右端的确定门槛。各 $a$ 处比固定在 $b$ 时的正向概率至多增加 $\epsilon/\sqrt{2\pi}$。故 (3) 第一项至多为
$$
 \Pr(t<p\le b,p_*\le b)+
 s\left(L+L/\epsilon+\epsilon/\sqrt{2\pi}+\alpha/2\right).
$$
若 $\sigma=0$，该项恰为 $s$，等于固定区间的概率。合并即证。门槛比较是单向的，这使得 $\sigma\downarrow0$ 时也不需要控制 $1/\sigma$。
