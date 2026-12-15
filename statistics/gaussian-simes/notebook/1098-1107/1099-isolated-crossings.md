# 1099　只有至多一个代表越过较低门槛时

2026-12-15。解析证明草稿，待独立复核。使用 [1098](1098-group-radius.md) 的设定和记号，特别是 $F,A_D,A_D^*$ 都是事件。以下 $\Pr$ 为实际联合高斯分布。允许奇异和任意秩。

## 1　分离参数和比较目标

固定 $0<m_0\le1$，各组总权重至少为 $m_0$。固定 $0\le h<1$，要求不同组代表之间的相关绝对值至多为 $h$。只在用到两个代表时需要这一条件。取
$$
 \delta=1-h,\quad \eta=\delta^2/1000,\quad \tau=1-\eta,\qquad
 0<\sigma\le\eta/100,\quad U=\sum_D u_D .
$$
可固定使用 $\sigma=\eta/100$ 作为组内 $s_{ij}$ 上界。下文所有常数以及 $a$ 充分大的起点可以依赖 $m_0,h,\sigma$，与组内项数、秩、最小单项权重无关。$C$ 表示可增大的这类正数。

用 $F^*$ 表示各代表 $X_D$ 按组权重 $g_D$ 进行检验的拒绝事件。记
$$
 N=\#\{D:|X_D|\ge\tau a\},\qquad
 \Omega=\mathbf1_F-\mathbf1_{F^*}
               -\sum_D(\mathbf1_{A_D}-\mathbf1_{A_D^*}).
$$
于是
$$
        \Pr(F)=\Pr(F^*)-\sum_D S_D+\mathbb E\Omega . \tag{1}
$$
组数 $k\le1/m_0$。本篇证明
$$
      \boxed{\quad
       \mathbb E[\Omega\mathbf1_{\{N\le1\}}]\le C\alpha U e^{-10a^2}.
      \quad} \tag{2}
$$
后面分别处理 $N\ge2$ 时的两类代价。

## 2　几个可反复使用的估计

写 $B=(1+\eta)a,\ T=(1+2\eta)a,\ q_0=G(T)/\alpha$。由 $x\le\lambda(x)\le x+1/x$，当 $a$ 充分大时
$$
 z(g_D/2)\le (1+\eta/4)a,\quad
 b_D=z(g_D)\in[a,(1+\eta/4)a],\quad q_0^{-1}\le C e^{3\eta a^2}.
                                                               \tag{3}
$$
后一个界由 $G(a)/G(T)\le (T/a)\exp((T^2-a^2)/2)$ 得到。

**很大的残差。** 记 $H_j=Z_j-X_{D(j)}$，其中 $D(j)$ 是 $j$ 所在组。由 [1098 式 (2)](1098-group-radius.md)，$\operatorname{sd}(H_j)\le2\sigma$ 且 $\sum_jw_j\operatorname{sd}(H_j)\le3U$。若中心正态变量 $R_j$ 满足 $\operatorname{sd}(R_j)\le\operatorname{sd}(H_j)$，令
$$
     L_j=4|R_j|/\eta,\qquad
     R=\alpha\sum_jw_j\,\mathbf1_{\{L_j\ge a\}}/G(L_j).
$$
则
$$
                   \mathbb ER\le C\alpha U e^{-10a^2}.             \tag{4}
$$
事实上 $L_j$ 是标准差 $t\le8\sigma/\eta\le0.08$ 的正态绝对值。$t=0$ 时无贡献，否则由密度积分和 $\lambda(y)\le 2y$ 对 $y\ge a\ge1$ 成立，
$$
 \mathbb E\frac{\mathbf1_{\{L_j\ge a\}}}{G(L_j)}
   =\frac1t\int_a^\infty\lambda(y)e^{-(t^{-2}-1)y^2/2}\,dy
   \le\frac{2t}{1-t^2}e^{-(t^{-2}-1)a^2/2}.
$$
将 $t$ 按权重相加即可。若一个成功集的所有成员均有 $L_j\ge z(w(S))$，则 $R\ge1$。只对一部分成员成立时，那部分的权重至多为 $R\,w(S)$。这些结论对所有成功集同时成立。只用组 $D$ 内各项定义 $R$ 时，(4) 中可用 $u_D$ 代替 $U$。

**代表超过 $B$。** 有
$$
           \Pr(|X_D|>B,\ A_D^c)\le C\alpha u_D e^{-10a^2}.         \tag{5}
$$
给定 $|X_D|=x>B$ 并按其符号同时翻转，组内投影写成 $\rho_{i_Dj}x+V_j$，$\operatorname{sd}(V_j)=s_{i_Dj}$。由 (3)，其均值超过 $z(g_D/2)$ 至少 $\eta a/2$，因为 $\sqrt{1-\sigma^2}(1+\eta)\ge1+3\eta/4$。若 $A_D$ 未发生，超过一半组权重未达标。对标准差 $0<s\le\sigma$ 的项，其失败概率至多为
$$
        \exp(-\eta^2a^2/(8s^2))\le(s/\sigma)e^{-10a^2}.
$$
最后一步由 $s^{-1}\exp(-\eta^2a^2/(8s^2))$ 在该区间递增。对 $s=0$ 的项直接计零。用 Markov 不等式、1098 式 (2) 以及 $G(B)\le\alpha$ 即得 (5)。

## 3　保留一个组，沿其代表方向移动

在 $N\le1$ 上，若有一个超过或达到 $\tau a$ 的代表，就把它所在的组记作 $D$。若没有，则预先指定第一组为 $D$。其他各组的 $A_E^*$ 均不成立，且 $F^*$ 恰等于 $A_D^*$，因为门槛至少为 $a$。由 $A_D\subset F$，有
$$
                 \Omega\le\mathbf1_{F\setminus A_D}.
$$
只需估计后者在这一区域内的概率。对各可能的 $D$ 另行求上界再相加。按 (5) 已可略去 $|X_D|>B$。

固定一个 $D$，将所有 $H_j$ 向 $X_D$ 投影，
$$
           H_j=\beta_j X_D+R_j,\qquad |\beta_j|\le 2\sigma .
$$
全部残差 $R_j$ 与 $X_D$ 独立，且满足 (4) 的要求。给定一个成功集，写 $z=z(w(S))\ge a$。删去所有组外成员及组内与 $X_D$ 反号的成员。对每个被删去的成员，
$$
       |H_j|\ge z-\tau a\ge\eta z,\qquad
       |R_j|\ge\eta z-2\sigma B\ge \eta z/4 .
$$
这里对组内反号成员还直接有 $|H_j|\ge z$。用 (4) 的 $R$ 可知被删去权重至多为 $R\,w(S)$。

若 $R\le1/2$，固定该符号及全部残差，将 $x=|X_D|$ 增加 $b=2R/(ca)$，$c=\sqrt{1-\sigma^2}$。保留的组内成员向选定符号增加至少 $cb$。因为 $\lambda\ge a$ 且 $-\log(1-R)\le2R$，删减后门槛上升至多为 $cb$。所以移动后 $A_D$ 一定成立。固定残差和符号时 $A_D$ 沿 $x$ 单调，因为组内每项斜率为正。移动前未发生而移动后发生的 $x$ 属于一个长度至多为 $b$ 的区间，概率至多为 $g(0)b$。这里仅用原样本在 $N\le1$ 和 $x\le B$ 的限制，移动后无需保留这些限制。

$R>1/2$ 的概率至多为 $2\mathbb ER$。合并 (4)、(5)，再对至多 $1/m_0$ 个 $D$ 相加，得到 (2)。
