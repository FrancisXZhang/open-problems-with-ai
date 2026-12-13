# 325　在末端保留高斯截面质量

2026-12-13。局部解析草稿，待独立复核。目标是让 [316](../313-318/316-shift-maximal.md) 和 [323](../319-324/323-convex-mixing.md) 的有限门槛余量只按幂次缩小。本篇证明两种情形共用的部分。[326](326-horizon.md) 分别给出常数。

## 1　函数与截面

令 $b^2\ge9/16$，$b<1$，$\sigma=\sqrt{1-b^2}$，此处及下文 $b>0$。采用 [313](../313-318/313-signed-score.md) 的 $G(t)=2\bar\Phi(t)$、$R(t)=2\phi(t)/G(t)$、切线延长函数 $L$。写
$$
 C_t(z)=\frac{L((bz-t)/\sigma)+L((-bz-t)/\sigma)}{G(t)},\quad
 F_t(z)=\frac{\Pr_N(|bz+\sigma N|\ge t)}{G(t)} ,
$$
$N$ 服从标准正态。取有限维标准正态 $Y$，$\|u_i\|\le1$，正权重 $w_i$ 合计 1，用一个独立标准正态 $N'$ 定义
$$
 X_i=\langle u_i,Y\rangle+\sqrt{1-\|u_i\|^2}\,N',\quad
 M_t=\sum_iw_i\mathbb E[C_t(X_i)\mid Y],\quad
 E_s=\{\exists t\in[a,s]:M_t\ge h-e_t\},\quad K_s=E_s^c .
$$
$e_t>0$ 连续不增，$a>0$，$h>1$。$K_s$ 为中心对称开凸集。对固定 $i$，置
$$
 Y_0\sim N(0,I-u_i u_i^\top),\quad
 q_t(z)=\Pr(Y_0+zu_i\notin K_t).
$$
如 [315](../313-318/315-shift-transfer.md)，$q_t(z)$ 给出 $X_i=z$ 时发生 $E_t$ 的条件概率。它在 $t$ 和 $|z|$ 上均不减，$1-q_t$ 对数凹。

## 2　宽度为两个剩余标准差的区间

对标准正态 $X$ 记 $H_t^0(z)=\mathbb E[\dot F_t(X)\mathbf1_{\{|X|\ge z\}}]$。取
$$
 t\ge5.6,\quad \sigma t\ge3.5,\quad
 x_t=bt-\sigma,\quad y_t=bt+\sigma\le t .
$$
则
$$
 H_t^0(z)\ge0.04\qquad (x_t\le z\le y_t) . \tag{1}
$$
由 [313 式 (4)](../313-318/313-signed-score.md)，
$$
 H_t^0(z)=R(t)\int_t^\infty \frac{G(v)}{G(t)}\frac b\sigma
 \{\phi((z-bv)/\sigma)-\phi((z+bv)/\sigma)\}\,dv .
$$
只在 $[t,t+1/t]$ 积分。此处 $G(v)/G(t)\ge(t/v)e^{-(v^2-t^2)/2}>1/3$，
$|z-bv|/\sigma\le1+1/3.5<1.3$ 且 $(z+bv)/\sigma>4$。又 $b/\sigma>1$，$R(t)\ge t$，故得 (1)。

同一带宽还给出
$$
 \mathbb E[F_t(X)\mathbf1_{\{|X|\le x_t\}}]\ge0.02 . \tag{2}
$$
左端为给定 $|bX+\sigma N|\ge t$ 时 $|X|\le x_t$ 的概率。由对称性可只取正侧，至少 $1-e^{-1}$ 的条件质量在 $[t,t+1/t]$。固定其中任意值 $v$，$X$ 条件分布为 $bv+\sigma N''$，$N''$ 标准正态。$-2\le N''\le-1.3$ 足以保证 $|X|\le x_t$，故左端至少 $(1-e^{-1})0.7\phi(2)>0.02$。

## 3　截面增量沿门槛传递

给定 $0<\lambda\le1$。设 $e_a\le0.01\lambda h$，并假定对一切所需 $t$ 有
$$
 \Pr\{\sup_{a\le r\le t}M_r(Y_0)\ge(1-\lambda/2)h\}\le p_0<1 .
 \tag{3}
$$
取 $t$ 满足第 2 节条件，取 $S\ge t$ 并置 $\ell=\lambda\sigma/(8S^2)$，$s=t+\ell$。那么
$$
 q_s(x_s)\le\max\{q_t(y_t),p_0\} .\tag{4}
$$

**证明。** $0<\theta=x_s/y_t<1$ 且 $1-\theta=(2\sigma-b\ell)/y_t\ge\sigma/t$。由 $R(u)\le u+1/u$，
$$
 1-G(s)/G(t)\le\ell(t+\ell+1/t)\le\lambda\sigma/(4t).
$$
取 $y_1+y_tu_i\in K_t$ 和 $\sup_{a\le r\le t} M_r(y_2)<(1-\lambda/2)h$。则 $y_2\in K_t$。令 $z=\theta(y_1+y_tu_i)+(1-\theta)y_2$。由凸性，$z\in K_t$ 且
$$
 M_t(z)\le h-e_t-(1-\theta)(\lambda h/2-e_t)
 <\frac{G(s)}{G(t)}(h-e_t) .
$$
因 $G(r)M_r(z)$ 随 $r$ 不增，$z\in K_s$。用 $z=\theta y_1+(1-\theta)y_2+x_su_i$，按 [323 式 (6)](../319-324/323-convex-mixing.md) 对 $Y_0$ 的测度使用对数凹性，得
$$
 1-q_s(x_s)\ge (1-q_t(y_t))^\theta(1-p_0)^{1-\theta}.
$$
这给出 (4)，包括 $Y_0$ 退化的情形。

取 $p_0<p_1<1$，记
$$
 f(t)=(\min\{q_t(x_t),p_1\}-p_0)_+,\qquad
 B(t)=f(t+\ell)-f(t).
$$
$f$ 不减，且由 (4)
$$
 0\le B(t)\le q_t(y_t)-q_t(x_t).
$$
当 $B(t)>0$ 时必有 $q_t(x_t)<p_1,\ q_t(y_t)>p_0$。任取 $T\le S$，若整段 $[T,S]$ 满足上述条件，就有
$$
 \int_T^S B(t)\,dt
 =\int_S^{S+\ell} f(t)\,dt-\int_T^{T+\ell} f(t)\,dt
 \ge\ell(f(S)-f(T+\ell)). \tag{5}
$$
这里使用固定的步长 $\ell$。只为这个比较把截面定义到 $S+\ell$，实际的停止比较仍截至 $S$。

## 4　把增量放进积分

如 313 和 [319](../319-324/319-thin-noise.md)，取均值 1 的 $U_t=1+l_t(C_t-1-D_t)$，$D_t=\mathbb E C_t(X)-1$，$1\le l_t\le1.01$。采用这两篇中 $H_t=l_t^{-1}\mathbb E[\dot U_t(X)\mathbf1_{\{|X|\ge z\}}]$ 的记号。假定
$$
 H_t(z)\ge H_t^0(z)-d_t\quad(0\le z\le t),\qquad H_t(z)\ge0\quad(z>t).
$$
即使 $q_t$ 有跳跃，按 [314 式 (2)](../313-318/314-log-slices.md) 并用 (1)，有
$$
 I_i(t):=\mathbb E[\mathbf1_{E_t}\dot U_t(X_i)]
 \ge 0.04 B(t)-1.01 d_t .\tag{6}
$$
事实上 Stieltjes 测度在 $[x_t,y_t]$ 上的质量至少为 $q_t(y_t)-q_t(x_t)$，其总质量至多 1。

最后由 $C_S\ge F_S$ 和 (2)，若 $q_S(x_S)\le p_1$ 则
$$
 \mathbb E[\mathbf1_{K_S}U_S(X_i)]\ge0.02(1-p_1)-n_S,\qquad
 n_S=l_S(1+D_S)-1 . \tag{7}
$$
这里及下篇的 $\mathbf1_{K_S}$ 均作用在 $Y$ 上。无论 $q_S(x_S)$ 多大，总有 $-n_S$ 的下界。若末端截面概率超过 $p_1$，则 $f(S)=p_1-p_0$，可转用 (5)。
