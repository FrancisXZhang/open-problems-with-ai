# 759　旧项质量远小于新增质量时，比较开关一条强相关

2026-12-15。解析证明草稿，待独立复核。用 [753](753-nearly-duplicate.md) 的模型。$X=X_j$ 的质量为 $t$，$Y=rX+\sigma Z$ 的质量为 $s$，$r\ge0$，$\sigma=\sqrt{1-r^2}>0$，其余旧项相互独立且独立于 $X$。$Z$ 是这些旧项与独立噪声的标准正态线性组合。令 $F_{\rm off}$ 表示把 $Y$ 中的 $rX$ 换成 $rN'$ 后的拒绝概率，$N'$ 为全新的独立标准正态，原表仍含 $X$。

固定 $a>0,\ c_*>0$。存在充分小的 $c>0$ 和 $c'>0$，当 $\alpha$ 充分小时，
$$
 \boxed{\quad
 t/s\le\alpha^a,\qquad
 \sigma^2\ell(s)\le c\ell(\alpha),\qquad
 D_s:=\sigma z_s\ge c_* t/s
 \quad\Longrightarrow\quad F\le F_{\rm off}-c't .
 \quad} \tag{1}
$$
常数允许依赖 $a,c_*$。这里 $\ell(v)=1+\log(1/v)$。取 $c$ 足够小使 $\sigma\le1/4$。

## 1　两项和余下旧表

仍令 $b=s+t$，$p=G(|X|),\ p_*=G(|Y|)$，用其他旧项定义 $A',U=Q'_t,V=Q'_s,W=Q'_b$。记其质量和为 $L=\alpha-b$。给定除 $X,N'$ 外的变量，令
$$
 K(v)=\Pr(p_*\le v\mid Z),\qquad C(u,v)=\Pr(p\le u,p_*\le v\mid Z).
$$
开关相关不改变 $K$，关掉时 $C(u,v)$ 变为 $uK(v)$。在 $A'$ 上，拒绝等价于 $p\le U$、$p_*\le V$、或两项都不超过 $W$。按 $p$ 的三个区间分开，得
$$
 F-F_{\rm off}
 =\mathbb E\mathbf1_{A'}[U K(W)-C(U,W)+C(W,W)-C(W,V)-W(K(W)-K(V))]. \tag{2}
$$
最后一项非正。由 $\mathbb E\mathbf1_{A'}(U-t)=tL$ 和 $W\le\alpha$，第一项至多为 $tL+t\alpha$。

第二项对应的联合概率至少为
$\Pr(p\le t,p_*\le s)-t L$，因为 $X$ 独立于余下旧表。该下界为 $t(1-o(1))$。事实上
$$
 \frac{r z_t-z_s}{\sigma}\longrightarrow+\infty .
$$
若 $z_t\ge 2z_s$，结论直接成立。否则由风险率上界
$z_t-z_s\ge c_2\log(s/t)/z_s$，故
$r z_t-z_s\ge(c_2 a\log(1/\alpha)-2D_s^2)/z_s$。
由 $D_s^2\le2c\ell(\alpha)$，取 $c$ 足够小即可。再用给定 $X$ 时 $Z$ 的独立标准正态分布。

## 2　窄区间的加权测度

记 $H=W-V\ge t$，$d\nu=\mathbf1_{A'}(H/t)d\Pr$。由 [752 第 2 节](752-weighted-exponential.md)，这是概率测度且 $\|\nu-\Pr\|_{\rm TV}=L$。当 $0\le\lambda\le z_\alpha/4$ 时还有
$$
 \int e^{\lambda |Z|}d\nu\le C e^{\lambda^2/2}. \tag{3}
$$
复查 752 的乘积展开。内部项截断于 $|X_i|\ge z$，$z\ge z_\alpha$。超出量的尾至多为 $e^{-zu}$，所以其 $\lambda$ 阶指数矩至多为 $z/(z-\lambda)\le 4/3$。因此该篇的 $K_\lambda$ 可取绝对常数，且 $w e^{\lambda z_w}\le e^{-z_w^2/4}\le1$ 对所有 $w\le\alpha$ 成立。得到 (3)。

将 (2) 中第三、第四项的差除以 $t$。给定 $Z$，换元 $Y=\pm z_v$，$X=(\pm z_v-\sigma Z)/r$。同时变号使正负两部分的期望相同，于是商为
$$
 \int B\,d\nu,\qquad
 B=\frac1H\int_V^W k(z_v,Z)\,
       \mathbf1_{\{|z_v-\sigma Z|\ge r z_W\}}\,dv,
 \qquad k(x,z)=\frac{\phi((z-\sigma x)/r)}{r\phi(z)}. \tag{4}
$$
密度比也等于 $\phi((x-\sigma z)/r)/(r\phi(x))$，来自相关为 $\sigma$ 的 $(Y,Z)$ 的联合正态密度。

令 $E=\{A', W\le(1+\sqrt\alpha)b,\ H\le2t\}$。由 $\mathbb E\mathbf1_{A'}(W-b)=bL$ 和 $\mathbb E\mathbf1_{A'}(H-t)=t L$，其补集在两测度下的概率均为 $O(\sqrt\alpha)$。有
$$
 0\le B\le\sup_{0\le x\le z_s}k(x,Z)\le C e^{2D_s|Z|}.
$$
取 $c$ 足够小使 $4D_s\le z_\alpha/4$。由 (3) 及原测度的高斯矩，任一测度下右端的二阶矩至多 $C e^{8D_s^2}$。Cauchy–Schwarz 给
$$
 \int B\,d\nu=\mathbb E[\mathbf1_E B]+o(1). \tag{5}
$$
具体地，对两测度之差的全变差测度使用同一不等式，总质量为 $2L$。再删去 $E^c$，合计损失至多 $C\alpha^{1/4}e^{4D_s^2}=o(1)$。这个估计同样适用于用上述密度比上界控制的任意函数。

## 3　窄区间内有固定比例不能两项同时过线

在 $E$ 上，所有 $\sigma z_v$ 都落在确定区间
$$
 J=[\sigma z_{(1+\sqrt\alpha)b},\ \sigma z_s],\qquad |J|=o(1).
$$
末式由 $t/s\to0$ 和风险率下界可得。忽略指示量时，(5) 右端至多为
$$
 \int_{\mathbb R}\sup_{\mu\in J}\frac1r\phi((z-\mu)/r)\,dz
 =1+|J|/(r\sqrt{2\pi})=1+o(1).
$$
等式由按 $J$ 左、中、右三段积分得到。

取 $0<\delta<\min(1/2,c_*/8)$。在 $E$ 上，限制 $W-\delta t\le v\le W$，这段占比至少为 $\delta/2$。由 $v\ge V\ge s$ 和 $z_W\ge z_s/2$，
$$
 \frac{z_v-r z_W}{\sigma}
 \le \frac{2\delta t}{s D_s}+\frac{D_s}{1+r}\le \tfrac12+D_s .
$$
故在 $D_s+1\le Z\le D_s+2$ 上，式 (4) 的指示量为零。这里 $z_v-\sigma Z>0$，因为 $\sigma\le1/4$ 且 $z_s\to\infty$。而该 $Z$ 区间内对所有 $v$ 都有 $k(z_v,Z)\ge c_3/\phi(Z)$，由 $|J|=o(1)$ 与 $r$ 的正下界即得。此下界在原标准正态下对该区间的积分为 $c_3>0$。删去 $E^c$ 至多损失 $o(1)$，可直接用 $C\sqrt\alpha\exp((D_s+2)^2/2)=o(1)$。于是 (5) 至多为 $1-c_3\delta/2+o(1)$。与第 1 节合并得到 (1)。
