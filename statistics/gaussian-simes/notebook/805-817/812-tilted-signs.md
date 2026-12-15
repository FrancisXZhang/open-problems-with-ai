# 812　在高斯核给出的权重下，符号和有足够大的偏移

2026-12-15。解析证明草稿，待独立复核。沿用 [811](811-sign-layers.md) 的序列和记号，特别是 $y=x/z,\ u=T/z,\ b=x/T,\ u^2\le32N$。本篇证明
$$
 \boxed{\qquad
 \liminf\frac{\mathbb E[Z f(x-Z)]}{x P}>0 .
 \qquad}\tag{1}
$$
若失败，因 811 式 (4) 比值非负，可先取趋于零的子列。再取子列，使 $b$ 有界或趋于无穷，后一情形再令 $y$ 有界或趋于无穷。下面在每一种情形得到矛盾。

## 1　$b\le K$，$K\ge1$ 固定

由 $z\le x$，有 $u\ge1/K$。先证
$$
 P\le C_K p_* (1+u)f(0). \tag{2}
$$
对 $j=0,1,\ldots$，在 $jT\le|Z|<(j+1)T$ 上，806 式 (3) 给出
$f(x-Z)\le f(0)\exp(-(j-K)_+^2/4)$。用 811 式 (3) 及其后结论，取 $L=\max(1,(j+1)u)$，该区域的原概率至多 $C p_*(j+1)(1+u)$。求和得 (2)。

有一批正层总概率至少 $c p_*(1+u)$，其 $m$ 满足
$$
 T/16\le mz\le 2KT.
$$
若 $u<16$，取首个正层 $m=1$ 或 $2$ 即可。若 $u\ge16$，取 $u/16\le m\le u/4$ 的全部允许层。它们至少有 $c u$ 个，$m\le\sqrt{2N}\le N/2$ 因为 $N\ge u^2/32\ge8$，所以由 811 式 (1) 各有 $p_m\ge c p_*$。

在任一所选层上，811 式 (2) 给
$$
 \Pr(|B|>mz/2\mid M=m)
 \le32\frac{N+m^2}{m^2 z^4}=o(1).
$$
确实 $mz\ge T/16$、$N/T^2\to0$、$z\to\infty$。因此 $T/32\le Z\le3KT$ 的原概率至少为 $c p_*(1+u)$。其上 $f(x-Z)\ge c_K f(0)$ 由 806 式 (3)。结合 (2)，$\nu$ 给该区间的概率至少为 $c'_K>0$。用 811 式 (4)，在该区间内被平均的量至少为
$$
 (T/32)\tanh(b/64)\ge c''_K x .
$$
这包括 $b\to0$ 的情形。

## 2　$b\to\infty$ 且 $1\le y\le K$

有 $z/T\to\infty$，故 $z^2/n\to\infty$。本节对 $|Z|\le z/2$ 与一个正层作比较。前者中若 $m=0$，则 $Z=B$，$|Z|\le H$，由 806 式 (4) 及 805 的指数变量比较，
$$
 \mathbb E[f(x-Z)\mid M=0]\le f(x)\mathbb E e^{xH/T^2}
 \le f(x)(1-K/T^2)^{-k}\le 2 f(x).
$$
无零层时略去。若 $|m|\ge1$，则 $|Z|\le z/2$ 强制 $H\ge z/2$，概率至多 $2^k e^{-z^2/4}$。在此区间上
$f(x-Z)\le f(x)\exp(Kz^2/(2T^2))$。因此非零层合计的该部分为 $o(p_* f(x))$，因为 $p_*\ge1/(N+1)$、$z^2/n\to\infty$。两部分之和至多 $3p_* f(x)$。

取首个正层 $m=1$ 或 $2$，$p_m\ge p_*/2$。在该层上 $H\le2N/z$ 的概率至少为 $1/2$。此时 $Z\ge z-2N/z>z/2$，且 $|x-mz|\le x$，故
$$
 f(x-Z)\ge f(x)\exp\left(-\frac{2xN}{zT^2}
                            -\frac{2N^2}{z^2T^2}\right)
 \ge f(x)/2
$$
在充分靠后的序列上成立。于是 $|Z|>z/2$ 的加权质量至少为 $p_* f(x)/8$，其 $\nu$ 概率有正下界。由 $z\ge x/K$ 及 $b\to\infty$，再用 811 式 (4) 即得矛盾。此处 $x=z$ 时偶数层中 $m=0$ 和 $m=2$ 同样接近 $x$，不能略去其中之一。

## 3　$b\to\infty$ 且 $y\to\infty$

取固定小常数 $\theta>0$。先取 $\theta<1/16$，用 $\theta y\le m\le 2\theta y$ 的全部允许层。因 $y\le2N$，有 $m\le N/2$。这些层至少有 $c_\theta y$ 个，每个都满足
$$
 p_m\ge p_* e^{-16\theta^2 y^2/N}
          \ge p_* e^{-512\theta^2 b^2}.
$$
这里 $y^2/N=b^2 u^2/N\le32 b^2$。同第 1 节，$mz\ge\theta x$ 给出 $|B|\le mz/2$ 的条件概率至少 $1/2$。于是 $\theta x/2\le Z\le3\theta x$。用 806 式 (3) 得
$$
 P\ge c_\theta y p_* f(0)
 \exp\left(-[512\theta^2+(1-\theta/2)^2/2]b^2\right).
 \tag{3}
$$

反之，$|Z|\le\theta x/8$ 的原概率至多为 $C y p_*$，因为 $y=b u\ge\max(1,u)$ 最终成立，可以对 $|Z|\le x$ 使用 811 式 (3)。由 806 第 1 节证明中的较精确斜率上界
$$
 (\log f)'(t)\le-(1-2n/T^2)t/T^2,\qquad t>0,
$$
该部分对 $P$ 的贡献至多为
$$
 C y p_* f(0)
 \exp\left(- (1-2n/T^2)(1-\theta/8)^2 b^2/2\right).
$$
可固定 $\theta=1/4096$，则
$$
 512\theta^2+(1-\theta/2)^2/2<(1-\theta/8)^2/2 .
$$
故和 (3) 比较，得到 $\nu(|Z|\le\theta x/8)=o(1)$。再用 811 式 (4)，比值下极限至少为 $\theta/8$，又一次矛盾。至此证明 (1)。
