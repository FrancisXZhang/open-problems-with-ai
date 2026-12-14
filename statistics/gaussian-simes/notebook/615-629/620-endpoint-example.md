# 620　相同经验极限可以给出不同的归一化接受概率

2026-12-14。解析证明草稿，待独立复核。这是对 [618](618-growing-core.md) 在 $c=0$ 时能否无条件取等的否定例子。例子中的拒绝率偏低，不构成双侧高斯 Simes 猜想的反例。

## 1　构造和极限

任取固定 $A>0$。令 $k=\lfloor A\sqrt m\rfloor$，$\delta=m^{-4}$，$\alpha=1-\delta$，$t=\alpha/m$。取相互独立的标准正态 $X,Y$，前 $k$ 项为
$$
 Z_j=X\cos(j\theta_m)+Y\sin(j\theta_m),\qquad 0\le j<k.
$$
其他 $m-k$ 项相互独立且独立于前 $k$ 项。先将 $\theta_m$ 取为非负数，满足
$$
 k\theta_m=o(t),\qquad \theta_m/\delta\to\lambda\in[0,\infty].
$$
例如 $\theta_m=\lambda m^{-4}$ 实现有限值，$\theta_m=m^{-2}$ 实现无穷大。记 $F_m$ 为原等权 Simes 拒绝概率。设 $R=\sqrt{X^2+Y^2}$，$g(0)=\sqrt{2/\pi}$。则
$$
 \boxed{\quad
 \lim_m\frac{1-F_m}{1-\alpha}
 =1+A^2 J(\lambda),\qquad
 J(\lambda)=\frac1\pi\mathbb E\min\!\left(\lambda,\frac{2}{g(0)R}\right).
 \quad} \tag{1}
$$
函数 $J$ 连续递增，$J(0)=0$，$J(\infty)=1$。最后一个值用 $R$ 的密度 $r e^{-r^2/2}$ 给出 $\mathbb E(1/R)=\sqrt{\pi/2}$。因此至少能得到区间 $[1,1+A^2]$ 上的全部极限值。

无论 $\lambda$ 如何，前 $k$ 项的 p 值经验测度都几乎必然趋于同一个随机点质量 $\nu=\delta_{2\bar\Phi(|X|)}$。这个记号中的 $\delta_x$ 表示点质量。由 [617 式 (2)](617-bridge-maximum.md)，$\Psi(A,0;\nu)=1$，因为原表只有一个均匀 p 值时每种质量都使 $B=1$。所以 $\lambda>0$ 时 [618 式 (1)](618-growing-core.md) 的下界严格。

## 2　所有仍有新增标签留在根外的映射

用 [609](../607-614/609-basin-sizes.md) 的辅助映射，记 $V_i=tN_i$，$L=\sum_i N_i$，$T=tL$，余量 $y=1-T$。给定映射后的原项接受概率为 $P_V$。由 [603 式 (2)](../603-606/603-random-mapping.md)，所求比值为 $\mathbb E[P_V/y]$。

对任意固定 $0<T<1$，若全部 $p_i\le T$ 则一定拒绝，若全部 $p_i>T$ 则一定接受。给定 $R$，观察角模 $\pi$ 均匀。事件 $p_i>T$ 对应同一圆弧平移 $i\theta_m$。若其指示量没有全部相同，观察角必在两端点各自扫过的长度至多 $k\theta_m$ 的弧内。空弧、全圆也满足上界。故
$$
 |P_V-y|\le 2k\theta_m/\pi .
$$
在 $L<m$ 时 $y\ge t$，这一部分逐张映射都有 $P_V/y=1+o(1)$，误差一致。

## 3　所有标签都走到原项的映射

由 [615 式 (1)](615-critical-density.md)，把前 $k$ 项合并成一个根来计算 $L$，得到
$$
 \Pr(L=m)=\frac{k}{m}\alpha^{m-k}\sim k/m .
$$
此时 $y=\delta$。接受要求至少一个 $p_i>\alpha$。反过来，若有一项 $p_i>\alpha$ 且 p 值极差小于 $t$，则全部 p 值都大于 $\alpha-t$。全体不能成功，任何真子集质量至多 $\alpha-t$，也不能成功。极差至多 $k\theta_m R$，因为 $2\bar\Phi$ 在正半轴上是 1-Lipschitz。

为避免对 $t/(k\theta_m)$ 的增长速度施加额外要求，只对已有某项 $p_i>\alpha$ 的样本估计极差。令 $z=z_\alpha$，$G=2\bar\Phi$，则 $z/\delta\to1/g(0)$。给定 $|Z_i|<z$，与该投影正交的平面坐标仍为独立标准正态。所以
$$
 \Pr(\exists i:\ p_i>\alpha,\ k\theta_mR\ge t)
 \le k\delta\Pr\{\sqrt{z^2+N^2}\ge t/(k\theta_m)\}=o(k\delta),
$$
其中 $N$ 标准正态，$\theta_m=0$ 时左边为零。因此在 $L=m$ 上一致有
$$
 P_V=\Pr(\min_i |Z_i|<z)+o(k\delta).
$$

## 4　并弧长度

给定 $R$，令 $b(R)=2\arcsin(\min(1,z/R))$，约定 $R=0$ 时取 $\pi$。单个事件是一段长 $b(R)$ 的弧。在 $R\ge2z$ 时 $b(R)\le\pi/3$，所有平移量总跨度小于 $\pi/2$，可在圆外空隙切开。并弧的总长度恰为
$$
 b(R)+(k-1)\min(\theta_m,b(R)).
$$
$R<2z$ 的概率为 $O(z^2)$，且 $k\theta_m=o(1)$，将上述公式用于这部分至多造成 $O(z^2)$ 概率误差。又 $\mathbb E b(R)=\pi\delta$。对几乎处处的 $R$，$b(R)/\delta\to2/(g(0)R)$，并由 $\arcsin(u)\le\pi u/2$ 得可积上界 $C/R$。故
$$
 \frac{\Pr(\min_i |Z_i|<z)}{k\delta}\to J(\lambda).
$$
第 2 节对总期望的贡献趋于 1，第 3 节的贡献趋于 $A^2J(\lambda)$，即得 (1)。

## 5　可取正定相关阵

给每个原项加入独立标准正态 $E_i$，换成
$\sqrt{1-m^{-28}}\,Z_i+m^{-14}E_i$。对各项原 p 值与新 p 值之差，期望绝对值至多 $\sqrt2 m^{-14}$。所以存在一项差值大于 $m^{-7}$ 的概率至多 $\sqrt2 k m^{-7}=o(\delta)$。原等权表仅有 $m$ 个可能的门槛，一项原始 p 值落在其中任一门槛的 $m^{-7}$ 邻域内的概率至多 $2m^{-6}$。对前 $k$ 项求和仍是 $o(\delta)$。除去以上事件，所有集合的比较结果都保持。故原拒绝概率之差为 $o(\delta)$。正定表有完全相同的极限，经验测度的极限也不变。其最小特征值没有统一正下界。
