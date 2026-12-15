# 775　即使复制对象的质量任意小，仍能比较一条强相关

2026-12-15。解析证明草稿，待独立复核。沿用 [774](774-star-pair-coupling.md)，其中 $a=1/64$。本篇处理 $0<t<s^{1+a}$。固定任意 $c_*>0$，若 $D_s\ge c_* t/s$，则对充分小的 $\alpha$，
$$
 \boxed{\quad F\le F_{\rm off}-c' t,\quad c'>0.\quad} \tag{1}
$$
这里 $F_{\rm off}$ 按 [759](../744-761/759-unequal-pair.md) 将 $Y$ 中的 $rX$ 替换为新的独立高斯噪声，其他相关不变。阈值和常数允许依赖 $c_*$。证明不要求 $\sigma^2\ell(s)\le c\ell(\alpha)$。

## 1　有利的项

沿用 759 式 (2)，右端的第一项至多 $t(L+\alpha)$，最后一项非正，$L=\alpha-b$。第二项所扣的概率至少为 $t(1-o(1))$。事实上由 $t\le s^{1+a}$ 和分位数渐近，
$$
 r z_t-z_s\ge (r\sqrt{1+a}-1-o(1))z_s\longrightarrow+\infty
$$
因为 $\sigma\le10^{-6}$。再用 $X$ 与余下旧表独立，和给定 $X$ 后 $Y$ 的正态分布即可。只需把第三、第四项的差除以 $t$ 后控制在严格小于 1 的固定常数内。

## 2　用耦合替换门槛区间的残差

记 $H=W-V$，$d\nu=\mathbf1_{A'} H\,d\Pr/t$。由 759 式 (4)，所需控制的商为 $\mathbb E_\nu B(Z)$，其中
$$
 B(z)=\frac1H\int_V^W k(z_v,z)\,
        \mathbf1_{\{|z_v-\sigma z|\ge r z_W\}}\,dv,
 \qquad k(x,z)=\frac{\phi((z-\sigma x)/r)}{r\phi(z)} .
$$
取 [773](773-coupled-residual.md) 的第二种测度，$h=b,\ u=s$，构造 $Z'$。则
$$
 \mathbb E_\nu B(Z)=\mathbb E_\nu B(Z')+o(1). \tag{2}
$$
为证此式，先注意对 $z_W\le x\le z_V$，全轴有 $k(x,z)\le C e^{x^2/2}\le C/s$，用 $k(x,z)=\phi((x-\sigma z)/r)/(r\phi(x))$。因此 $|Z|,|Z'|$ 之一超过 $100 z_s$ 的代价至多 $Cs^7$。在其余部分，密度及其对第二个参数的一阶导数都至多为
$$
 C(1+z_s)\exp(200\sigma z_s^2)\le C s^{-1/48}.
$$
用 773 式 (1)，$\nu(|Z-Z'|>s^{1/12})\le C s^{1/6}$，故还能以 $o(1)$ 代价去掉此事件。

现在密度变化至多 $C s^{1/12-1/48}$。若指示量改变，则 $Z'$ 必在两个切点 $(z_v\pm r z_W)/\sigma$ 之一的 $s^{1/12}$ 邻域内。给定 $V,W$，$Z'$ 仍为标准正态。对 $V\le v\le W$ 先积分邻域概率再除以 $H$，得到至多 $C s^{1/12}$。乘以密度上界后仍为 $o(1)$。这一步只要求 $\sigma>0$，切点可以任意远。得 (2)。

## 3　独立残差下的损失

给定门槛，$k(z_v,z)\phi(z)$ 是均值 $\sigma z_v$、标准差 $r$ 的正态密度，所以 $\mathbb E_\nu[B(Z')\mid V,W]\le1$。事件 $E=\{W\le2b,\ H\le2t\}$ 的 $\nu$ 概率趋于 1，因为 $\mathbb E\mathbf1_{A'}(W-b)=bL$，$\mathbb E\mathbf1_{A'}(H-t)=tL$，且 $\nu$ 与原测度总变差距离为 $L$。

在 $E$ 上有 $z_W\ge z_s/2$。取 $0<\delta<\min(1/2,c_*/8)$，对 $W-\delta t\le v\le W$，有
$$
 \frac{z_v-r z_W}{\sigma}
 \le \frac{2\delta t}{s D_s}+\frac{\sigma z_W}{1+r}
 \le \tfrac12+\sigma z_v .
$$
因此 $z\in[\sigma z_v+1,\sigma z_v+2]$ 时，$0<z_v-\sigma z< r z_W$，指示量为零。这段在上述正态密度下的质量有固定正下界。所用 $v$ 区间占比至少为 $\delta/2$，得到 $\mathbb E_\nu B(Z')\le 1-c''$，其中 $c''>0$。由 (2) 和第 1 节即得 (1)。
