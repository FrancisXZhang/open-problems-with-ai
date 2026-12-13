# 217　小水平下 $m\le\alpha^{-0.42}$ 的双侧高斯 Simes 不等式

2026-12-13。集中写出 [216](182-216/216-exponent-042.md) 的解析证明草稿，便于逐行复核。无需先读其他笔记。本文未经独立审查或形式化验证，不声称首次发现，也不解决一般猜想。末尾列出有限计算的范围。

## 1　命题

置 $\gamma=21/50$。存在绝对常数 $\alpha_0>0$，使得对每个 $0<\alpha\le\alpha_0$，任意有限个联合中心高斯随机变量 $Z_i$，各自方差为 1，相关矩阵可奇异，正权重合计 1，最小权重至少为 $\alpha^\gamma$，有
$$
F=P\{\exists S\ne\varnothing:\ \max_{i\in S}p_i\le\alpha w(S)\}\le\alpha,\qquad
p_i=2\Phi(-|Z_i|),\quad w(S)=\sum_{i\in S}w_i.
$$
等权 $w_i=1/m$ 时，取最小的 $k$ 个 p 值可知事件等价于存在 $k$ 使 $p_{(k)}\le k\alpha/m$，权重条件等价于 $m\le\alpha^{-0.42}$。

假设命题为假，取 $\alpha\downarrow0$ 的严格反例序列。在各自水平下取满足这些约束且项数 $n$ 最少的严格反例。合并后权重仍满足下界。完全重合或反号的项可合并，因为含其中之一的成功集合可加入其他复制项。故所有不同项的绝对相关都小于 1。

记 $G(x)=2\bar\Phi(x),\ g=2\phi,\ R=g/G,\ z_t=G^{-1}(t),\ a=z_\alpha,\ w_0=\alpha^\gamma$。令 $r_{ij}=|\rho_{ij}|,\ \sigma_{ij}=\sqrt{1-r_{ij}^2},\ \lambda(r)=(1-r)/(1+r)$。用 $K,k>0$ 表示可改变的绝对常数。所有幂次比较均随 $\alpha\downarrow0$，误差在所列指标中一致。分部积分给出 $x\le R(x)\le x+1/x$，且 $R'=R(R-x)\ge0$。因此
$$
G(x)\le e^{-x^2/2},\quad
\log(1/\alpha)=a^2/2+O(\log a),\quad
n\le\alpha^{-\gamma},\quad z_{3\alpha w_0/4}\le 1.2a .
$$
最后用 $1+\gamma<1.2^2$。任意固定次幂的 $a$ 或 $\log(1/\alpha)$ 记入 $\alpha^{-o(1)}$。

## 2　给定一个坐标的正交残差

任意一批成功集合的并仍成功。原双侧规则的最大成功集记为 $S$，质量 $q$，无成功时取空集。分给各成员份额 $w_i/q$，未入选或无成功时为零。故
$$
F/\alpha=\sum_i w_i H_i,\qquad H_i=\alpha^{-1}\mathbb E[\mathbf1_{\{i\in S\}}/q].
$$

固定 $i$。将高斯变量写成同一标准高斯向量的单位投影。各方向调号使其与参考方向内积为 $r_j=r_{ij}\ge0$，再用参考投影的符号乘整个样本。由正交分解和残差的中心对称性，有
$$
x=|Z_i|,\qquad |Z_j|=|Y_j(x)|,\quad Y_j(x)=r_j x+V_j,\quad
V_i=0,\quad \operatorname{Var} V_j=\sigma_j^2=1-r_j^2 .
$$
$V_j$ 是同一个正交补标准高斯向量 $W$ 的线性函数，$W$ 独立于密度为 $g$ 的 $x$。对 $j\ne i$ 写 $U_j=V_j/\sigma_j$。

取 $c=(2a)^{-2}$，只保留 $r_j\ge c$ 的项，只允许正向投影 $Y_j$ 达标，保持原权重。这个局部规则的最大成功质量记为 $Q(x)$，若其中没有 $i$ 则置零。给定 $W$ 后 $Q$ 不减，首次为正的位置 $X$ 存在且可达，因为候选集有限且条件闭，并有 $a\le X\le z_{\alpha w_i}$。写
$$
p=G(X)/\alpha,\qquad
\Delta=1-\int_X^\infty\frac{g(x)}{\alpha Q(x)}\,dx,\qquad D_i=\mathbb E\Delta .
$$
由于 $Q(x)\ge Q(X)\ge p$ 对 $x\ge X$ 成立，改用 $p$ 作分母时积分为 1，故 $0\le\Delta\le1$，并有
$$
\Delta\ge\frac{G(y)}{G(X)}\left(1-\frac p{Q(y)}\right)\qquad(y\ge X). \tag{1}
$$

### 2.1　首次局部成功以前的份额

在 $x\ge X$ 上，原规则包含局部成功集合。较早 $x<X$ 但原规则选中 $i$ 时，记 $z=z_{\alpha q}$，有 $a\le z\le x\le 2a$。按 $s^2=a^2+l,\ t^2=s^2+1,\ s\le z<t$ 分段，$l$ 为非负整数。只有 $O(a^2)$ 段。保留原集合中 $r_j\ge c$ 且 $Y_j(x)\ge z$ 的项，质量 $q_+$，包括 $i$。被删者一定满足 $|V_j|\ge s-1/(2a)$，因为 $cx\le1/(2a)$。故
$$
(q-q_+)/q\le B_s=\frac{\alpha}{G(t)}\sum_j w_j\mathbf1_{\{|V_j|\ge s-1/(2a)\}},
\qquad \mathbb E B_s\le K\alpha .
$$
这里 $G(s-1/(2a))/G(t)\le K$，用风险率上界积分即可。

该段条件积分的密度至多 $g(x)/G(t)$，总积分至多 $G(s)/G(t)\le K$。若 $B_s<1/2$，提高 $x$ 至 $x+(z_{\alpha q_+}-z)/c$ 后保留项足以局部成功，故
$$
0<X-x\le \log(q/q_+)/(cs)\le 2B_s/(cs).
$$
同段内上端点 $X$ 相同，积分密度又至多 $g(s)/G(t)\le Ks$。合并 $B_s\ge1/2$ 情形，整段积分至多 $K B_s/c$。取期望求和得 $H_i\le1-D_i+K a^4\alpha$。严格违反因而要求
$$
\sum_i w_iD_i\le K a^4\alpha,\qquad
D_i\le K a^4\alpha/w_i\le K a^4\alpha^{1-\gamma}. \tag{2}
$$

### 2.2　首次位置集中在中位数附近

令 $b$ 为 $X$ 的中位数，$P_0=G(b)/\alpha$。有
$$
\mathbb E|X-b|\le K D_i/c. \tag{3}
$$
证明如下。写 $x_v=z_{\alpha v}$。换元 $u=G(x)/\alpha$ 并将 $1/p-1/Q$ 写成 $v^{-2}$ 的积分，得
$$
D_i=\int_0^1\frac{dv}{v^2}\int_0^v
[P(Q(x_u)\ge v)-P(X\le x_v)]\,du .
$$
给定残差后若 $v\le p$，两个指示量同为 1。若 $v>p$，第一个指示量非零需 $u\le p$，恰好恢复原积分。特别地 $Q(x_v)\ge v$ 等价于 $X\le x_v$。

设 $t=x_v$，$E=\{W:X\le t\}$，其高斯测度为 $l$。若 $x_u\ge t+1/t$，则 $\{Q(x_u)\ge v\}$ 包含 $E$ 的开 $c/t$ 邻域，因为每个允许的投影斜率至少为 $c$，残差方向长度至多为 1。半径 $0<d\le1$ 的邻域比 $E$ 多出的高斯测度至少为 $k d\min(l,1-l)$。为见此，令 $f=\min(1,\mathrm{dist}(\cdot,E)/d)$，邻域增量为 $e$。若 $e<(1-l)/2$，取独立标准高斯 $W,W'$，则
$$
l(1-l)\le \mathbb E|f(W)-f(W')|
\le\sqrt{\pi/2}\,\mathbb E\|\nabla f(W)\|\le\sqrt{\pi/2}\,e/d .
$$
中间一步沿 $W\cos s+W'\sin s,\ 0\le s\le\pi/2$ 积分，位置和速度在每一时刻独立且标准高斯。$E$ 是有限多个闭多面体的并，距离截断函数 Lipschitz，几乎处处梯度为零或模至多 $1/d$，非零部分限于新增邻域。空集和全集直接成立，$e\ge(1-l)/2$ 也立即成立。

只取 $u\le G(t+1/t)/\alpha$，区间长度至少 $k v$，因为 $R(t)\le t+1/t$。又 $|dv|/v\ge t\,dt$。故 $D_i\ge k c\int_a^\infty\min(P(X\le t),P(X>t))\,dt$，右端即 $kc\,\mathbb E|X-b|$。

### 2.3　带内伙伴及其余量

对 $j\ne i,\ r_j\ge c$ 取 $h_j=c\sigma_j/(100b)$，记
$$
T_j=\{(1-r_j)b-4h_j\le V_j<(1-r_j)b-3h_j\}.
$$
标准化后宽度为 $c/(100b)$，位置接近 $b\sqrt{\lambda(r_j)}$，故 $P(T_j)\ge k(c/b)e^{-\lambda(r_j)b^2/2}$。在 $T_j$ 且 $|X-b|\le h_j$ 时，
$$
X-5h_j\le Y_j(X)< X-2h_j,\qquad p\le2P_0.
$$
若 $j$ 已在局部成功集合中，则 (1) 给出 $\Delta\ge1-G(X)/G(X-2h_j)\ge k b h_j$。若不在其中，则在 $y=X+1/(20b)$ 处，所有这类项同时达到 $X$，可加入原集合。记其总质量为 $M$，则 $Q(y)\ge p+M$，$G(y)/G(X)\ge k$，由 (1) 得 $\Delta\ge k\min(1,M/P_0)$。

由此有两条下界，和式只计不同于 $i$ 的允许项。
$$
\begin{aligned}
D_i&\ge k a^{-K}\sum_{j:r_j\ge c,\ j\ne i} w_j\sigma_j e^{-\lambda(r_j)b^2/2},\\
D_i&\ge k a^{-K}\min(\sigma_j,w_j/P_0)e^{-\lambda(r_j)b^2/2}
\qquad(j\ne i,\ r_j\ge c). \tag{4}
\end{aligned}
$$
第一式将 $w_j b h_j\mathbf1_{T_j}$ 相加。满足 $|X-b|\le h_j$ 者按已入选和未入选两组分别由 $K\Delta$ 控制，其余者合计至多 $b|X-b|$，再用 (3)。第二式只取一个伙伴。若 $T_j$ 至少一半概率有 $|X-b|>h_j$，直接用 (3) 下界 $D_i$。否则用另外一半概率上的两种 $\Delta$ 下界。这样只损失一次 $\sigma_j$。

## 3　排除近乎重合的方向

取 $C=\{j:\sigma_j\le1/a\}$，含 $i$，$s=\max_{j\in C}\sigma_j$。有 $\lambda(r_j)b^2\le2$ 对这些成员成立。由 (2)、(4) 第二式和 $w_j/P_0\ge w_0$，得
$$
s\le K a^K\alpha^{1-\gamma}.
$$
这里 $1-\gamma>\gamma$。假设 $s>0$，把全部 $C$ 的权重合并至 $i$。记 $w=w(C),\ z=z_{\alpha w},\ L=w_0/(100a)$。于是 $s/L$ 比 $a$ 的任意负幂还小。

先说明以趋于 1 的残差概率，$X\ge z$。由 (2)、(3)，通常有 $|X-b|\le a^{-4},\ \Delta\le1/10$。此时 $0.9P_0\le p\le Q(X)\le1.3P_0$。所以局部入选者满足 $Y_j(X)\ge b-1/a$，从而 $V_j\ge(1-r_j)b-2/a$。后一事件的概率至多 $K e^{-\lambda(r_j)b^2/2}$，因为标准化门槛 $v-d$ 中 $v=b\sqrt{\lambda(r_j)},\ d=2/(a\sigma_j)$ 满足 $vd\le2b/a$。由 (4) 第一式，组外允许项中满足此残差条件者的期望质量至多 $K a^K D_i$，因其 $\sigma_j>1/a$。该量为 $o(w_0)$，故概率趋于 1 时没有这样的组外成员。于是 $Q(X)\le w$，得到 $X\ge z$。

又以概率 $1-o(1)$，所有 $j\in C$ 和所有 $a\le x\le2a$ 满足 $|Y_j(x)-x|\le L$，因为 $1-r_j\le s^2$，例外概率至多 $2n e^{-L^2/(8s^2)}$。在 $y=z+2L$ 处全组达到 $z$，故 $X\le y$，$Q(y)\ge w$。若 $Q(y)>w$，则 $Q(y)\ge w+w_0$。由 $X\ge z$、$G(y)/G(z)\ge1/2$ 及 (1) 得 $\Delta\ge w_0/4$。其概率为 $o(1)$，故通常 $Q(y)=w$。

若在 $z\le x\le z+L$ 内有组外未允许的项达标，或任何项在负侧达标，则某个 $|V_j|\ge a-1/(2a)$，概率至多 $K n\alpha=o(1)$。这里未允许项有 $r_j<c$。因此在前述残差条件同时成立时，任一原成功集到位置 $y$ 时在局部规则下仍然成功。与整个 $C$ 取并，因 $Q(y)=w$，原成功集只能在 $C$ 内。它也不能是 $C$ 的真子集，因为
$$
z_{\alpha(w-w_0)}-z\ge\frac{\log(w/(w-w_0))}{R(z_{\alpha w_0})}\ge\frac{w_0}{2a}=50L,
$$
而组内投影至多 $z+2L$。此处 $w\ge2w_0$。

取 $j\in C$ 达到 $s$。在以上残差事件上再要求 $V_j\le-s/2$，概率仍有固定正下界。在 $z\le x\le z+s/4$ 时组员 $j$ 未达标，原规则失败，合并后因 $i$ 达标成功。由残差与 $x$ 独立，新增概率至少 $k s g(z)\ge k s a\alpha w$。

相反，若原规则成功而合并后失败，原成功集必须包含某个组员 $k$ 且不包含 $i$。设原质量为 $q$，则 $|Z_k|\ge z_{\alpha q}$，$|Z_i|< z_{\alpha(q+w_0)}$，否则加入 $i$ 后换成合并后的代表依然成功。门槛差至少为 $w_0/(2a)$。将 $Z_k$ 调号使其与 $Z_i$ 正相关，差的方差至多 $2s^2$。故总损失至多
$$
2n e^{-w_0^2/(16a^2s^2)}=o(s a\alpha w).
$$
此式对任意小的 $s>0$ 一致，令 $t=w_0/(4as)\ge k a^{-K}\alpha^{-(1-2\gamma)}$，用 $t e^{-t^2}$ 最终递减即可。于是合并后仍为严格反例，与最少项假设矛盾。

## 4　最大相关及每行的伙伴数

因此对全部不同项 $\sigma_{ij}>1/a$。第 3 节开头关于组外项的论证适用于只有参考项的组，故通常 $Q(X)=w_i$。与 $p\ge0.9 P_0$ 合并得
$$
w_i\le P_0\le2w_i .
$$
一对权重写作 $u=\alpha^P\ge v=\alpha^Q$，$0\le P\le Q\le\gamma$。取权重较大者为参考。由 (2)、(4) 第二式及 $e^{-b^2/2}\ge G(b)\ge\alpha u$，得 $v(\alpha u)^{\lambda(r)}\le K a^K\alpha$，其中 $r$ 为该对绝对相关且 $r\ge c$。因此 $Q+(1+P)\lambda(r)\ge1-o(1)$，从而
$$
\mu=\max_{i\ne j}r_{ij}\le\gamma+o(1)<R_0=0.421 .
$$

对固定 $0.23\le t\le0.40$，还可限制每一行的伙伴数，
$$
\#\{j\ne i:r_{ij}\ge t\}\le\alpha^{-b(t)-o(1)},\qquad
b(t)=(1+\gamma)\lambda(t)-(1-\gamma). \tag{5}
$$
为证此式，固定行权重 $u=\alpha^P$，下文的 $b$ 仍为本行中位数。把伙伴按 $r_j$ 及 $\log w_j/\log\alpha$ 两个参数，分别切成长度至多 $1/\log(1/\alpha)$ 的等分区间，总格数 $O(\log^2(1/\alpha))$。取其中一格的 $N$ 个伙伴，记代表参数为 $r,Q$。令 $h=a^{-3}$，
$$
M=\sum_{\rm 格内}w_j\mathbf1_{\{-4h\le U_j-b\sqrt{\lambda(r_j)}\le-3h\}} .
$$
有 $\mathbb E\min(1,M/u)\le K a^K D_i$。先去掉 $|X-b|>h/2$，概率由 (3) 控制。其余情形由于 $\sigma_j>0.9$，带内投影在 $[X-5h,X-2h]$，若有一个已入选则 $\Delta\ge k a h$。否则增加 $22h$ 后全部达到 $X$，由 (1) 和 $p\le3u$ 得 $\Delta\ge k\min(1,M/u)$。

置 $s=(1+P)\lambda(r)$，由 $b^2/2=(1+P)\log(1/\alpha)+O(\log a)$，带内概率为 $\alpha^{s+o(1)}$。调号后的残差相关上界为
$$
\frac{R_0-0.23^2}{1-R_0^2}<\psi=0.45 .
$$
因为两残差协方差为调号后的原相关减 $r_jr_k$。用 $U_j+U_k$ 的上尾，两个带内事件的交集概率至多为 $\alpha^{2s/(1+\psi)-o(1)}$。从而
$$
\mathbb E M=N\alpha^{Q+s+o(1)},\qquad
\mathbb E M^2\le\alpha^{-o(1)}(N\alpha^{2Q+s}+N^2\alpha^{2Q+2s/(1+\psi)}).
$$
由柯西不等式，$\mathbb E\min(1,M/u)\ge(\mathbb E M)^2/(u\mathbb E M+\mathbb E M^2)$。故
$$
\min\{N\alpha^{s+(Q-P)_+},\alpha^{2s\psi/(1+\psi)}\}\le\alpha^{1-P-o(1)} .
$$
第二项指数至多 $(1+\gamma)\lambda(0.23)\,2\psi/(1+\psi)<1-\gamma$。必由第一项满足上界，得 $N\le\alpha^{1-\max(P,Q)-s-o(1)}$。对格子求和即得 (5)。

## 5　从独立等号中分离出每一对的余量

以下改用 $t_i=\alpha w_i,\ t(S)=\sum_{i\in S}t_i$。令 $A_S$ 为只用集合 $S$ 中的坐标、保留原 $t_i$ 的拒绝指示，$A_\varnothing=0$。定义
$$
B_T=\sum_{S\subseteq T}(-1)^{|T|-|S|}A_S,\qquad
A_S=\sum_{T\subseteq S}B_T .
$$
第二式按每个子集的系数相消得到。独立时 $\mathbb E A_S=t(S)$。事实上对 $i\in S$，将 $p_i$ 强制为零后的最大成功集记为 $C_i$。恢复 $p_i$ 后，若 $p_i\le t(C_i)$，则原最大成功集就是 $C_i$。否则不可能有包含 $i$ 的成功集。因此分给 $i$ 的份额为 $t_i\mathbf1_{\{p_i\le t(C_i)\}}/t(C_i)$，给定其余坐标的条件期望等于 $t_i$。求和即得独立等号，特别地独立时 $\mathbb E B_T=0$ 对 $|T|\ge2$ 成立。

定义
$$
P_{ij}=t_i+t_j-\mathbb E A_{\{i,j\}}=-\mathbb E B_{\{i,j\}},\qquad D=\sum_{i<j}P_{ij}.
$$
$D$ 与第 2 节的 $D_i$ 分别定义。对一对权重 $u\ge v$，令 $t=\alpha u,\ s=\alpha v,\ T=t+s,\ r=r_{ij},\ d(r)=2/(1+r)$。有
$$
P_{ij}\ge k\alpha^2uvr^2a^2,\qquad
P_{ij}\ge k_\epsilon a^{-1}\alpha^{d(r)}v u^{d(r)-1}\quad(r\ge\epsilon>0).
\tag{6}
$$
这里 $\epsilon$ 固定，两个下界都只须证到 $r\le R_0$。

写 $J(x,y)=P(p_i\le x,p_j\le y)$。两项规则在两种单项事件和两者均不超过 $T$ 的事件的并上成功。利用 $J$ 的对称性，
$$
P_{ij}=t[J(t,T)/t-J(T,T)/T]+s[J(s,T)/s-J(T,T)/T].
$$
令 $b=z_T,\ \sigma=\sqrt{1-r^2}$，写 $H_b(x)=P(|N(rx,\sigma^2)|\ge b)$。第二个括号为 $\int_0^1[H_b(z_{\ell s})-H_b(z_{\ell T})]\,d\ell$，第一个把 $s$ 换成 $t$。两者都非负，因为对 $x\ge0$，
$$
H_b'(x)=\frac r\sigma\phi((b-rx)/\sigma)(1-e^{-2brx/\sigma^2})\ge0 .
$$
只取第二个括号的 $3/4\le\ell\le1$。两个分位数之间的 $x$ 满足 $a\le b\le x\le1.2a$。由 $T/s\ge2$ 和 $R(x)\le x+1/x$，区间长度至少 $k/a$。有 $r(b^2+x^2)/(bx)\le R_0(1+1.2)<1$，故
$$
\phi((b-rx)/\sigma)\ge\phi(b)\exp(brx/2).
$$
对 $y=brx\ge0$ 用 $e^{y/2}(1-e^{-2y})\ge k y$ 和 $\phi(b)\ge bT/2$，得 $H_b'(x)\ge k r^2 a^3 T$。积分后乘 $s$ 得 (6) 第一式。当 $r\ge\epsilon$，由 $0<b-rx\le(1-r)b$ 得 $H_b'(x)\ge k_\epsilon e^{-\lambda(r)b^2/2}\ge k_\epsilon T^{d(r)-1}$，同样积分得到第二式。

## 6　三项误差的逐样本上界

写 $A=A_{[n]}$，$N=\#\{i:p_i\le t_i\}$，$J_2$ 为满足 $p_i>t_i,\ p_j>t_j,\ \max(p_i,p_j)\le t_i+t_j$ 的无序对数。令
$$
H=A-N+\binom N2-J_2=A-\sum_{|T|\le2}B_T,\qquad
F=\alpha-D+\mathbb E H . \tag{7}
$$
当 $N=1,2$ 时 $H\le0$。当 $N\ge3$ 时 $H\le\binom N3$。若 $N=0$ 且 $H>0$，则 $J_2=0$，存在至少三项的成功集，且没有单项或两项成功。以下给出 $H_+=\max(H,0)$ 的上界。所有三元组均使用不同下标。

若某个固定大小的相关子阵最小特征值有固定正下界，最大特征值至多 $1/\theta$，其中 $0<\theta\le1$，则这些 p 值相对于均匀乘积测度的密度至多为
$$
K\prod_j x_j^{\theta-1}\qquad (0<x_j<1). \tag{8}
$$
在给定各个符号的点 $\pm z_{x_j}$ 上，高斯密度与独立密度之比至多 $K\exp((1-\theta)\sum_j z_{x_j}^2/2)$，再用 $e^{z_x^2/2}\le1/x$ 并对所有符号取平均。以下各处的 $\theta$ 都有固定正下界，子阵维数为 3 或 4。

对每个三元组使用适用的 $\theta$，令 $c=3\theta$。以下三个量是各三元组对 $\mathbb E H_+$ 的上界贡献，省略常数和 $1+\log(1/\alpha)$ 的固定次幂。
$$
\begin{array}{ll}
\text{三个单项成功} & \alpha^c(w_iw_jw_k)^\theta,\\
\text{无一项达到成功质量的四分之一} &
\alpha^c Q^{c-3}w_iw_jw_k,\quad Q\ge\max(w_i,w_j,w_k),\\
\text{有一项达到成功质量的四分之一} &
\alpha^c L^{c-1}w_k,\quad L=w_i\ge w_j\ge w_k .
\end{array}\tag{9}
$$
第一行是对 $\binom N3$ 的每一项直接积分。对其余两行，只考虑 $N=J_2=0$，取一个成功集，质量记为 $s$。

- 若每个成员的权重小于 $s/4$，取 $Q=2^{-l}$ 使 $Q/2<s\le Q$。总共只有 $O(1+\log(1/\alpha))$ 个这样的尺度，因为 $s\ge w_0$。该集内有序不同三项的乘积权重和至少为 $s(3s/4)(s/2)$，逐项选择时最多排除两项。每个成员均满足 $p_i\le\alpha Q$ 和 $w_i\le Q$。所以用所有满足这些限制的有序三项之乘积权重和乘 $K Q^{-3}$ 即可上界事件指示。用 (8) 积分给出第二行。
- 否则按权重递减排列该集，前两项为 $i,j$，其中 $L=w_i\ge s/4$。不存在两项成功，故 $l=i,j$ 中至少一个满足 $\alpha(w_i+w_j)<p_l\le\alpha s$。置 $y=p_l/\alpha-w_i-w_j>0$。前两项之外的成员总质量至少 $\max(w_0,y)$。因而对满足 $w_k\le w_j$ 的第三项按 $w_k/\max(w_0,y)$ 求和，要求三项均有 $p\le\min(\alpha,4\alpha L)$，对 $l$ 的两种选择都计入。这样至少原集合的其余项都被计入，合计至少为 1。积分时除 $l$ 外两项各贡献至多 $K(\alpha L)^\theta$。利用 $p_l\ge\alpha L$，剩下的积分除 $w_k$ 外至多为
$$
\alpha(\alpha L)^{\theta-1}\int_0^{3L}\frac{dy}{\max(y,w_0)}
\le K\alpha(\alpha L)^{\theta-1}(1+\log(1/\alpha)).
$$
这就给出第三行，且 $w_k$ 一定为三者中最小的权重。

在这些逐样本的上界中，三项的 p 值都不超过 $\alpha$。若还知道有第四个不同坐标的 p 值也不超过 $\alpha$，可以先对满足条件的第四项计数，再用四维的 (8)。每个四元组的积分量即为按四维参数 $\theta$ 计算的 (9) 再乘 $K\alpha^\theta$。

## 7　最大绝对相关不超过 $r_w=81/800$

$\mu=0$ 时由独立等号排除严格反例。以下只考虑 $\mu>0$，有 $D>0$。先给出一个对小子集的带符号期望估计。

### 7.1　容斥系数的支撑及二阶导数

令 $|T|=k$。若 $B_T\ne0$，则全部 $i\in T$ 满足 $p_i\le t(T)$，否则对该坐标配对相消。固定 $T$ 中权重最小的 $j$，将含与不含 $j$ 的子集配对，至少有一对在加入 $j$ 后才成功。取其中包含 $j$ 的成功集 $C$。至少有一个 $l\in C$ 满足
$$
t(C)-t_j<p_l\le t(C).
$$
若 $C$ 只有 $j$，结论立即成立。否则删除 $j$ 后不能使其余成员全部达标。对固定 $k$，可能的区间至多 $2^k$ 个，故独立时的支撑概率 $q_T$ 满足
$$
q_T\le K_k\alpha^k\min_{i\in T}w_i,\qquad
q_T\le K\alpha^3 L^2 S\quad(k=3),
\tag{10}
$$
其中 $L,S$ 为三项最大和最小权重。第二式用到 $t(T)\le3\alpha L$。

记该子阵为 $I+E$。若其非对角元的绝对值至多为固定 $r_*$，且 $(k-1)r_*<1$，插值矩阵 $C_b=I+bE$ 在 $0\le b\le1$ 时特征值均在 $[1-(k-1)r_*,1+(k-1)r_*]$ 内。记其正态密度为 $f_b$，则
$$
\begin{aligned}
\partial_b\log f_b(y)&=\tfrac12(-\operatorname{tr}(C_b^{-1}E)+y^\top C_b^{-1}E C_b^{-1}y),\\
|\partial_b^2 f_b(y)|&\le K_k\Big(\sum_{i<j\in T}\rho_{ij}^2\Big)(1+\|y\|^4)f_b(y).
\end{aligned}
$$
第二行对第一行再求导并加上第一行的平方即可。常数可依赖这里固定的 $r_*$。特征值界同时给出可积的高斯衰减，因此可以在积分号下求导。取 $\theta_k=(1+(k-1)r_*)^{-1}-1/1000$。相对于独立密度 $f_0$，$(1+\|y\|^4) f_b/f_0$ 的 $1/(1-\theta_k)$ 次矩一致有界，因为 $C_b^{-1}-\theta_k I$ 的特征值至少为 $1/1000$。在 $b=0$ 处 $B_T$ 的期望为零，其一阶导数也为零，后者因 $E$ 对角线为零、$B_T$ 在各坐标分别为偶函数。对二阶导数应用 Hölder 不等式及 $|B_T|\le2^k$，积分两次得
$$
|\mathbb E B_T|\le K_k\Big(\sum_{i<j\in T}\rho_{ij}^2\Big) q_T^{\theta_k}\qquad(k\ge2).
\tag{11}
$$

### 7.2　$0<\mu\le 1/100$

对 $3\le k\le11$ 取 $r_*=1/100$。每一对至多出现于 $n^{k-2}$ 个这样的集合。在含一对权重 $u\ge v$ 的集合内有
$$
(\min_{l\in T}w_l)^{\theta_k}/(uv)\le\alpha^{-\gamma(2-\theta_k)}.
$$
故 (10)、(11) 求和后与 (6) 第一式之和相比，额外因子的幂次至少为
$$
k\theta_k-2-\gamma(k-\theta_k)\ge76093/850000>0.
$$
于是 $\sum_{3\le |T|\le 11}|\mathbb E B_T|=o(D)$。

令 $H_{12}=A-\sum_{|T|\le11}B_T$，$N_0=\#\{i:p_i\le\alpha\}$。当 $N_0<12$ 时，其余所有系数为零。当 $N_0\ge12$ 时，在截断和中只需计入这 $N_0$ 个坐标内的子集，用 $|B_T|\le2^{|T|}$ 得 $|H_{12}|\le K\binom{N_0}{12}$。任意指定十二项同时达标，则某种符号选择的高斯和至少为 $12a$，方差至多 $12(1+11\mu)$。对 $2^{12}$ 种符号求和，得
$$
\mathbb E|H_{12}|\le\alpha^{12/(1+11\mu)-12\gamma-o(1)}.\tag{12}
$$
由 (6)，$D\ge k a^2\mu^2\alpha^{2+2\gamma}$。取子列使 $\mu$ 收敛。

1. 若极限为正，$12/(1+11/100)-12\gamma>2+2\gamma$，故 (12) 为 $o(D)$。
2. 若极限为零且 $\mu\ge\alpha^2$，用 $12-12\gamma>6+2\gamma$ 得同样结论。
3. 若 $0<\mu<\alpha^2$，则 $n\mu=o(1)$，可对整个矩阵插值，特征值最终在 $[1/2,2]$。独立时 $\mathbb E_0 H_{12}=0$，一阶导数也为零。由 $\|E\|_{\rm op}\le n\mu$ 和第 7.1 节的对数密度导数公式，
$$
|\partial_b^2 f_b(y)|\le K n^2\mu^2(n+\|y\|^2)^2 f_b(y).
$$
在各十二项同时达标的事件上用 Hölder 不等式。由各坐标的标准高斯边际及三角不等式，有 $\|(n+\|Y\|^2)^2\|_{100}\le K n^2$。用 (12) 的带符号和估计每个事件的概率，再对所有十二元组相加，得
$$
|\partial_b^2\mathbb E_b H_{12}|
\le K n^{16}\mu^2\alpha^{12\cdot0.99-o(1)}=o(D),
$$
因为 $12\cdot0.99-16\gamma>2+2\gamma$。积分两次便有 $|\mathbb E H_{12}|=o(D)$。

所以此范围内不可能有严格反例序列。

### 7.3　$1/100<\mu\le r_w$

先在 (11) 取 $k=3,\ r_*=r_w$，记 $\theta=(1+2r_w)^{-1}-1/1000$。由 (10)，对每个三元组有
$$
|\mathbb E B_T|\le K\alpha^{3\theta}\Big(\sum_{i<j\in T}\rho_{ij}^2\Big)L^{2\theta}S^\theta.
$$
固定权重 $u\ge v$ 的一对，则 $S\le v$。对第三项求和，因 $2\theta\ge1$，有 $\sum L^{2\theta}\le nu^{2\theta}+1$。除以 $uv$ 后的权重因子至多
$$
v^{\theta-1}(n u^{2\theta-1}+1/u)\le2\alpha^{-\gamma(2-\theta)}.
$$
与 (6) 第一式比较，$3\theta-2-\gamma(2-\theta)=15749/24050000>0$，故 $\sum_{|T|=3}|\mathbb E B_T|=o(D)$。

余项 $H_4=A-\sum_{|T|\le3}B_T$ 在 $N_0\le3$ 时为零。否则有 $H_4\le H_++\sum_{|T|=3}|B_T|$，右侧所有参与的三项均有第四个不同坐标满足 $p_l\le\alpha$。可先乘上这些第四项的个数再积分。对每个四元组设最大绝对相关为 $r$，取 $\nu\le1/(1+3r)$ 如下文所列。因 $1-3r\ge1-3r_w>0$，可用 (8)。由 (9) 和 (10) 的区间限制，四个上界依次为
$$
K\alpha^{4\nu}(1+\log(1/\alpha))
\ \times\quad
\begin{cases}
(w_iw_jw_k)^\nu,\\
Q^{3\nu-3}w_iw_jw_k,\\
L^{3\nu-1}w_k,\\
L^{2\nu}S^\nu .
\end{cases}
$$
最后一行用 $\int_I x^{\nu-1}\,dx\le |I|^\nu/\nu$ 对宽度 $\alpha S$ 的区间积分。该区间涉及的坐标不必是最小权重项。

两种 $\nu$ 都满足 $3\nu-1\ge1,\ 2\nu\ge1$。前两行的权重因子至多为 $\alpha^{-3\gamma(1-\nu)}w_iw_jw_k$，第三行至多为 $w_iw_k$，最后一行至多为 $\alpha^{-\gamma(1-\nu)}LS$。若三个权重相等，指定两个不同位置分别作为最大和最小权重。下文的 $s$ 表示保留的权重个数，取 2 或 3。

- 若 $r<1/100$，用 $\nu=100/103$，对四个位置求和时权重乘积之和至多 $n^{4-s}$。因 $1+3(1-\nu)\le3-\nu$，总贡献至多 $\alpha^{4\nu-\gamma(3-\nu)-o(1)}$。其指数超过 $2+2\gamma$ 达 $197/1030$，而 $D\ge k a^2\alpha^{2+2\gamma}$。
- 若 $r\ge1/100$，取 $\nu=1/(1+3r_w)$，固定达到最大相关的一对，权重为 $u,v$，并列时按下标选择。除以 $uv$ 后对其余位置求和，每个无权位置在固定对中至多损失 $1/w_0$，在其余位置至多损失 $n$。带权位置或者抵消或者求和至多 1。因此仍只损失 $\alpha^{-\gamma(4-s)}$。该对总贡献至多 $uv\alpha^{4\nu-\gamma(3-\nu)-o(1)}$，其中指数超过 2 达 $6791/52150$。由 (6) 第一式，该贡献为 $o(P_{ij})$，误差对所有这些对一致。

综上，$\mathbb E H_4\le o(D)$。加回三阶的带符号期望得到 $F\le\alpha-D+o(D)$，排除这个区间的严格反例序列。

## 8　存在绝对相关超过 $r_w$ 的一对

由 (6) 第二式应用于达到 $\mu$ 的一对，得
$$
D\ge k a^{-1}\alpha^{(1+\gamma)2/(1+r_w)}.
$$
我们直接将 (9) 的总和与 $D$ 比较。对每个三元组，将三条边的绝对相关写成 $r\ge t\ge t'$，固定达到 $r$ 的一对，并列时按下标选取。相关子阵的最小特征值至少为 $1-2R_0>0$。

### 8.1　三条边都很弱的情形

设 $r<1/10000$。取 $c_*=3/(1+2/10000)$，在 (8) 用 $\theta=c_*/3$。由 $\sum_i w_i^\theta\le n^{1-\theta}$，(9) 首行合计至多 $K\alpha^{c_*-\gamma(3-c_*)}$。第二行用 $Q\ge w_0$ 得同样的幂次，再乘尺度数。第三行用 $\sum_i w_i^{c_*-1}\le1$，对 $k$ 依权重求和至多 1，对 $j$ 求和至多 $n$。故三行合计至多 $\alpha^{c_*-\gamma-o(1)}$，为 $o(D)$，因为
$$
c_*-\gamma-(1+\gamma)\frac2{1+r_w}=\frac{37633}{73431350}>0 .
$$

### 8.2　固定最大相关的一对

以下 $r\ge1/10000$。设该对权重为 $u=\alpha^P\ge v=\alpha^Q$。本节用 $Q'$ 表示 (9) 第二行的质量尺度，以免与指数 $Q$ 混淆。称其余那个坐标为第三项，不要求它的权重最小。按第二大的绝对相关 $t$ 分组。

| $t$ 的范围 | 第三项个数的上界指数 $b$ | $c$ 的下界 $c_0$ |
|---|---:|---:|
| $[0,0.23)$ | $21/50$ | $1.877$ |
| $[0.23,0.28)$ | $38/123$ | $1.808$ |
| $[0.28,0.32)$ | $7/32$ | $1.754$ |
| $[0.32,0.35)$ | $5/33$ | $1.715$ |
| $[0.35,0.38)$ | $14/135$ | $1.678$ |
| $[0.38,0.40)$ | $4/69$ | $1.653$ |
| $[0.40,0.421]$ | $1/35$ | $1.628$ |

第一行用 $n\le\alpha^{-\gamma}$。其余行里第三项与固定对的某个端点的绝对相关至少达到左端点，故由 (5)，对固定的一对和一行，第三项至多有 $\alpha^{-b-o(1)}$ 种选择。设该行右端点为 $s$，置
$$
t_*=\min(s,r),\quad
\ell=(r+\sqrt{r^2+8t_*^2})/2,\quad \theta=1/(1+\ell),\quad
c=3\theta,\quad d=2/(1+r),\quad h=c-d .
$$
最大特征值至多为 $1+\ell$。对二次型先把系数与向量坐标都取绝对值，再把两条较弱的边增大到 $t_*$。所得矩阵的非对角部分在固定对的反对称方向有特征值 $-r$，另外两个根解 $x^2-rx-2t_*^2=0$。因此 (8)、(9) 可在该行对所固定的一对统一用上述 $\theta$。由 $\ell\le2r$ 有 $h\ge\lambda(r)/(1+2r)>0$。

用 (6) 第二式中 $\epsilon=1/10000$ 的下界 $k_\epsilon a^{-1}\alpha^d v u^{d-1}$ 作分母。对第三项求和后，以下所有比值的上界均省略 $\alpha^{-o(1)}$ 因子，包括有序位置排列、对数尺度数及分母的 $a^{-1}$ 所带来的因子。

1. 对 (9) 第一行，第三项的 $\theta$ 次幂权重和至多为 $\alpha^{-b(1-\theta)-o(1)}$。比值幂次至少为
$$
h+(1+\theta-d)P+(\theta-1)Q-b(1-\theta)
\ge h-(\gamma+b)(1-c/3),
$$
因为 $\theta\ge1/(1+2r)\ge d-1$。
2. 第二行对第三项权重求和至多 $\alpha^{-b-o(1)}Q'$，比值至多为 $\alpha^{h-b}(Q')^{c-2}u^{2-d}$。若 $c\ge2$，末两因子至多 1。若 $c<2$，用 $Q'\ge u$ 得二者乘积至多 $u^h\le1$。故比值幂次至少为 $h-b$。
3. 第三行若固定对含最大权重位置，则 $L=u,\ w_k\le v$，比值至多为 $\alpha^{h-b}u^h$。若固定对不含最大权重位置，则固定对恰为按权重排序的 $j,k$，有 $w_k=v$。此时 $\sum_{\rm 第三项}L^{c-1}\le\alpha^{-b(2-c)_+-o(1)}$，在 $c\ge2$ 时由权重和得到，在 $1<c<2$ 时由凹性得到。因此后一种比值的幂次至少为
$$
h-\gamma(d-1)-b(2-c)_+ .
$$

### 8.3　七组的指数差

固定一行，$c$ 随 $r$ 不增，代入 $r=R_0$ 再向下取三位小数即得表中 $c_0$。当 $r\le s$ 时，
$$
h=\frac{\lambda(r)}{1+2r},\qquad
h-\gamma(d-1)=\lambda(r)\left(\frac1{1+2r}-\gamma\right).
$$
两者递减，括号在这里为正。当 $r\ge s$ 时，$\ell-r\ge0.17,\ \ell'\le0.78$，因为两项最不利的选择均为 $s=0.23,\ r=R_0$，代入根式平方即可。由
$$
2(1+0.17/(1+R_0))^2>3\cdot0.78
$$
得 $h'=2/(1+r)^2-3\ell'/(1+\ell)^2>0$。又 $d$ 递减，所以 $h$ 与 $h-\gamma(d-1)$ 的下界均可在 $r=s$ 计算。

令 $h_0=\lambda(s)/(1+2s)$。只需验证每一行的三个有理数
$$
h_0-(\gamma+b)(1-c_0/3),\qquad
h_0-b,\qquad
\lambda(s)(1/(1+2s)-\gamma)-b(2-c_0)_+
$$
均为正。代入表中数值，21 个数的最小值为 $3941/448950>0$，出现在第一行第二个数。于是所有这些比值一致趋于零。先乘回各自的两项余量，再将所有指定对求和，连同第 8.1 节得 $\mathbb E H\le o(D)$。由 (7)，$F\le\alpha-D+o(D)<\alpha$ 对子列的充分靠后部分成立。

第 7、8 节覆盖所有可能的无限子列，和最初的严格反例序列矛盾。这就完成了第 1 节命题的推导。

## 9　检查范围与未解决部分

在仓库根目录运行以下命令。最后一个程序使用本篇的参数。前两个开发阶段的程序有部分参数不同，只将相同的组合逻辑用于本篇的检查。

~~~sh
cd statistics/gaussian-simes/notebook/checks
python3 guard.py -- python3 audit_polynomial_range.py
python3 guard.py -- python3 audit_neighbor_range.py
python3 guard.py -- python3 audit_cluster_range.py
~~~

- [早期检查](results/polynomial-range-checks.txt) 和 [三项及四项检查](results/neighbor-range-checks.txt) 枚举小规模的整数和均匀 p 值格子，核对包含关系、容斥支撑和加权分摊。后者含 89,358 个格子，其中 10,137 个格子的四阶及以上余项为正。两组测试有重叠。
- [参数检查程序](checks/audit_cluster_range.py) 和 [实际输出](results/cluster-range-checks.txt) 以分数和平方比较核对本文的固定常数与七行表格。还检查了四个坐标的 135,534 种格子和合并组组合中，失去拒绝必然满足的门槛条件。
- 这些程序均不能替代对解析证明的核查。特别需要另行复核第 2 节的中位数控制、第 3 节多个残差事件的同步使用、第 4 节的二阶矩界，以及第 6 至 8 节的逐样本分摊和一致极限。这些步骤尚未形式化。

本篇未给出 $\alpha_0$ 的具体值。对等权情形可推出，当 $m$ 充分大时，全部 $0<\alpha\le m^{-50/21}$ 都在命题范围内。它无法给出固定水平如 $0.05$ 下所有项数的结论，也未排除小水平下项数增长更快的反例。
