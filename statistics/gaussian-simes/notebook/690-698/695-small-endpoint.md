# 695　两个单位方向很近时，至少一个端点的更小邻域质量很低

2026-12-15。条件定理，解析证明草稿待独立复核。设最小元及 $u,v,\sigma,l$ 如 [691](691-close-unit-pair.md)，令 $V_u(r)=\mu\{w:d_u(w)\le r\}$。则对所有充分接近的不同单位支撑直线，
$$
 \boxed{\qquad
 \min\{V_u(\sigma^3),V_v(\sigma^3)\}
       \le C\,\sigma^{1/3}\big(\log(1/\sigma)\big)^{2/3}.
 \qquad} \tag{1}
$$
此处包括中心本身的质量。与 [693](693-annulus-obstruction.md) 的中间距离下界结合，可同时检验不同尺度的集中。

## 1　一组重要样本上的两个正态不能相差太多

取 [694 式 (1)](694-spherical-samples.md) 给出的数据事件 $\mathcal A$，概率至少为 $e^{-C_0d}$。对某个固定大常数 $J$，有
$$
 \Pr(\mathcal A,\ \sigma |W|\ge J/d)<\tfrac14 e^{-C_0d} . \tag{2}
$$
为证此式，假如左边至少为右边，在这份数据上重复 [692](692-rotate-pair.md) 的旋转论证，把 $h_0$ 改为 $J/d$。现列出具体需要的界，以说明常数选择不依赖 $J$。

由 $\mathcal A$ 中 $B,|X|$ 的上界，[692 第 1 节](692-rotate-pair.md) 给出 $D_{s_0}\le d^{1/8}$，其中 $s_0$ 固定。故只对残差的事件
$$
 D_{s_0}\le d^{1/8},\qquad J/(\sigma d)\le|W|\le C_0\sqrt d
$$
有概率至少 $e^{-(C_0+1)d}$。取固定 $k$，$\theta=1/\sqrt k$，使 [692 式 (3)](692-rotate-pair.md) 成立。按该篇第 2 节限制新正态的符号和大小，两个输出 p 值之间可放入宽度 $\delta=b_0 J/d$ 的同一类区间，$b_0$ 仅依赖 $\theta$。这里 $\sigma|\widetilde W|\le\sigma(C_0\sqrt d+2)=o(1)$，对 $J$ 只用下界。

本次对所有方向都仅用区间平均，故 $L_+(t)$ 的平均至多 $2/\sqrt\delta$。仍可在与 $k,J$ 无关的固定正比例输出上要求 $L_-\le C_1 d^{1/4},\ L_+(t)\le C_1/\sqrt\delta$。先按 [692 第 4 节](692-rotate-pair.md) 固定足够大的 $k$，使无条件成功概率至少 $e^{-d/8}$。因此
$$
 e^{-d}\ge\delta e^{-d/8}\exp[-C_2(1+\sqrt d+1/\delta)] .
$$
取固定 $J$ 足够大使 $C_2/(b_0 J)\le1/8$，再令 $\sigma$ 充分小就矛盾。故 (2) 成立。

## 2　两个小邻域里的 p 值同时接近中心值

对 $i=u,v$，$w$ 满足 $d_i(w)\le\sigma^3$ 时，将 $Z_w$ 改号使其与 $Z_i$ 相关非负，记为 $Z_w^{(i)}$。两者差的边际方差至多 $2\sigma^6$。于是除了概率至多 $2e^{d-C_3^2d/4}$ 的数据外，
$$
 \int_{\{d_i(w)\le\sigma^3\}}\Pr_N\{
   |Z_w^{(i)}-Z_i|>C_3\sigma^3\sqrt d\}\,d\mu(w)\le e^{-d}.
$$
这是对无条件高斯尾界使用 Markov 不等式。固定 $C_3$ 足够大，使两个例外集合概率之和小于 $e^{-C_0d}/4$。由 (2) 可选一份同时满足以上要求、$\mathcal A$ 及 $\sigma|W|<J/d$ 的数据，取对应的切点 $t$。

有 $|X-Z|\le C_4/d$，因为 $\sigma^2|X|=o(1/d)$。由 [678](../676-689/678-narrow-levels.md) 的正态尾概率对数导数界及 $|X|\le C_0\sqrt{\log d}$，
$$
 q-p\le C_5 p\sqrt{\log d}/d,\qquad
 t\le C_6\sqrt{\log d}/d . \tag{3}
$$
后一式用 $c_0t^2\le q-t$ 及 $p\le t$。同样，对两小邻域中除去质量至多 $e^{-d}$ 的部分，产生的 p 值和相应的中心值之差至多
$$
 \xi\,t,\qquad \xi=C_7\sigma^3\sqrt{d\log d}.
$$
这里所说质量包括方向抽样与各自私有噪声的条件分布。使用 $q/p\le2$ 及 $C_3\sigma^3\sqrt d=o(1)$ 即得。

## 3　看较早或较晚的端点

若 $t\le2\xi/c_0$，较早端点 $i$ 的小邻域除上述例外都落在 $[0,2t]$。由 $B\le C_0\sqrt d$，
$$
 V_i(\sigma^3)\le \exp(-d)+C_8\sqrt{d\xi}
 \le \exp(-d)+C_9\sigma^{3/4}(\log d)^{1/4}.
$$
末步使用 $d\le C_0'/\sigma$。

若 $t>2\xi/c_0$，则 $\xi t<(q-t)/2$，较晚端点 $i$ 的邻域除例外都落在 $(t,t+2(q-t)]$。由 (3)，这个区间在 $[0,1]$ 内。由 $B_t^+\le C_0\sqrt d$，
$$
 V_i(\sigma^3)\le \exp(-d)+C_{10}\sqrt{d(q-t)}
        \le \exp(-d)+ C_{11}\sqrt{(\log d)/d}.
$$
代入 [691 式 (1)](691-close-unit-pair.md) 即得 (1)。

例如，[693 第 3 节](693-annulus-obstruction.md) 中取相邻的 $\theta_j,\theta_{j+1}$，两端质量之小者为 $C\,8^{-(j+1)/4}$，但 (1) 的右边至多为常数乘 $\exp(-8^j/3)8^{2j/3}$，故该例被本篇排除。这个结论仍允许在某些小邻域分散到很多方向。一般猜想未解决。
