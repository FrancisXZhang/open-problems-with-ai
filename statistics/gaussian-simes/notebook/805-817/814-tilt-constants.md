# 814　用一次区间比较给第 812 篇的偏移下界赋值

2026-12-15。解析证明草稿，待独立复核。以下给出 [812](812-tilted-signs.md) 的独立定量替代，使用 [806](806-smooth-signs.md)、[810](810-sign-exchange.md)、[811](811-sign-layers.md) 的非渐近估计。取
$$
 C=2^{38},\qquad \theta=2^{-12},\qquad
 T^2\ge Cn,\quad z^2\ge T^2/(32N),\quad z\le x\le 2Nz,\quad 2\le N\le n .
$$
特别有 $z^2\ge2^{33}$。用 $u=T/z,\ y=x/z,\ p_m=\Pr(M=m),\ p_*=\max_m p_m$ 及
$$
 P=\mathbb E f(x-Z),\quad d\nu=f(x-Z)\,d\Pr/P,\qquad
 R=\theta\max(x,T),\quad a=R/z=\theta\max(y,u) .
$$
目标是
$$
 \boxed{\quad \nu(|Z|\ge R)\ge1/200,\qquad
 \mathbb E[Z f(x-Z)]\ge P x\,\theta^2/800 .\quad} \tag{1}
$$
所有分层都按 $M$ 进行。先比较两侧对 $P$ 的贡献。

## 1　$a\ge1/4$ 时的中心质量

由 811 第 1 节，给定 $D,M=m$，$Z$ 的条件均值是 $m(z+H/N)$，减去这个均值后的条件二阶矩再对 $D$ 平均至多 $4N/z^2$。当 $|m|>2a$ 时，进入 $|Z|<R$ 的条件概率（只给定 $M=m$）至多为 $16N/(m^2 z^4)$。其余层至多 $4a+1$ 个。又 $\sum_{m>2a,\ m\text{ 正整数}} m^{-2}\le1/a$，对 $a<1/2$ 用总和小于 2，其余用积分。因此
$$
 \Pr(|Z|<R)\le p_*(4a+1+32N/(a z^4))\le9a p_*,
$$
其中 $N/(a^2 z^4)\le 1/(C\theta^2 z^2)$。若 $x\ge T$，中心部分对 $P$ 的贡献至多为 $9a p_* f(x-R)$。若 $x<T$，上界换成 $9a p_* f(0)$。

## 2　$a\ge1/4$ 时选择正层

在 $0\le m\le N/2$ 的允许层上，可以加强 811 式 (1) 为
$$
 p_m\ge p_*\exp(-m^2/N).
$$
事实上相邻比 $p_{j-2}/p_j$ 的对数至多 $4(j-1)/N$，从 $j=m$ 开始每次减 2，所有 $j-1$ 之和至多 $m^2/4$。

当 $a\ge1$ 时，取 $2a\le m\le4a$ 的所有允许层。因 $y\le2N,\ u\le\sqrt{32N}\le4N$，有 $4a\le N/2$。该区间至少包含 $a/2$ 个允许层，故概率和至少为 $(a/2)p_*\exp(-16 a^2/N)$。当 $1/4\le a<1$ 时，$N$ 偶数取 $m=2$，$N$ 奇数取 $m=3$，概率至少为 $p_*/3$，由精确相邻比可见。两种情形选出的 $m$ 都满足 $2a\le m\le12a$。

对每一选中层，由 811 式 (2) 有
$$
 \Pr(|B|>mz/4\mid M=m)
 \le128\frac{N+m^2}{m^2 z^4}
 \le128\left(\frac1{4C\theta^2 z^2}+\frac1{z^4}\right)<1/2 .
$$
因此 $3R/2\le Z\le15R$ 的原概率至少为
$$
 (a/6)p_*\exp(-16a^2/N).
$$
若 $x\ge T$，此时 $Z\le x$。用 806 式 (3)，
$$
 \frac{f(x-Z)}{f(x-R)}
 \ge\exp\left(\frac{(x-R)^2-(x-3R/2)^2}{4T^2}\right)
 \ge e^{\theta x^2/(5T^2)} .
$$
而 $16a^2/N\le512\theta^2 x^2/T^2<\theta x^2/(5T^2)$。所以所选区间对 $P$ 的贡献至少为 $(a/6)p_* f(x-R)$。

若 $x<T$，则 $0\le Z\le15\theta T<T$，故 $f(x-Z)\ge e^{-1/2}f(0)$。且 $16a^2/N\le512\theta^2<1/2$，因此贡献至少为 $(a/18)p_* f(0)$，用 $e<3$。和第 1 节比较，得到 $\nu(|Z|\ge R)\ge 1/(1+9\cdot18)>1/200$。

## 3　$a<1/4$

此时 $y,u<1/(4\theta)=1024$，因而 $z^2>2^{18}n$。在 $M=0$ 的层（如果存在），由 806 式 (4) 和 $H$ 的指数矩比较，
$$
 \mathbb E[f(x-Z)\mid M=0]\le f(x)(1-y/T^2)^{-k}
 \le f(x)\exp(2ky/T^2)\le2 f(x).
$$
在 $|M|\ge1$ 的所有层上，$|Z|<R$ 要求 $H\ge z/2$，概率至多 $2^k e^{-z^2/4}$。且此时 $f(x-Z)\le f(x)e^{y z^2/(2T^2)}$。非零层的中心贡献因此至多 $f(x)2^k e^{-z^2/5}\le p_* f(x)$，用 $p_*\ge1/(N+1)$ 和 $z^2>2^{18} n$。中心总贡献至多为 $3 p_* f(x)$。

选首个正层，$m=1$ 或 $2$。其概率至少 $p_*/2$，其中 $H\le2N/z$ 的比例至少 $1/2$。于是在这部分，$Z\ge z-2N/z>z/2$，且 $|x-mz|\le x$。用 806 式 (3)，
$$
 \frac{f(x-Z)}{f(x)}
 \ge\exp[-2yN/T^2-2N^2/(z^2T^2)]\ge1/2 .
$$
最后用 $N/T^2\le1/C,\ y<1024,\ z^2>2^{18} n$。所以外侧贡献至少 $p_* f(x)/8$，又有 $\nu(|Z|\ge R)\ge1/25$。

## 4　合并

按 811 式 (4)，比值 $\mathbb E[Z f(x-Z)]/P$ 至少为
$$
 \tfrac1{200} R\tanh(xR/(2T^2)).
$$
若 $x\le T$，则 $R=\theta T$，用 $0\le t\le1$ 时 $\tanh t\ge t/2$。若 $x\ge T$，则 $R=\theta x$，用 $\tanh(xR/(2T^2))\ge \tanh(\theta/2)\ge\theta/4$。两者都给出 (1)。特别地 $\theta^2/800>6/C$，足以吸收 810 式 (1) 的误差。
