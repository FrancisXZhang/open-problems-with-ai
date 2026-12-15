# 822　远处直接比较概率，补足整条半轴

2026-12-15。解析证明草稿，待独立复核。沿用 [818](818-pooled-triples.md) 和 [821](821-triple-excess.md) 的记号和假设。即
$$
 0<M\le10^{-3},\qquad M z^2\ge0.99,\qquad 0<z<y<b,\qquad
 T=0.024z/M .
$$
本篇证明
$$
 \boxed{\qquad \langle K\rangle_b-\langle L\rangle_y-\langle H\rangle_z>0 .\qquad} \tag{1}
$$
关键在于 $x\ge T$ 时只比较概率的大小。以下写 $s=z^2\ge990,\ \eta=0.024$。

## 1　平移不超过 $3z$ 时的上界

在 $0\le x\le3z$，条件于 $Z_i=x$，每一项均值的绝对值都不超过 $3Mz$。若另两项绝对值均至少为 $z$，必有一种符号的和至少为 $2z$。该和的条件方差至多 $2(1+M)$，因为去掉回归部分只会减小方差。对三个起点与四种符号求和，
$$
 H(x)\le12 e^{-(1-3M)^2s/(1+M)}\le12 e^{-s+0.007s}.
$$
在 $z\le y\le 2z$ 时，同理对单项使用方差至多 1，
$$
 L(x)\le12e^{-(y-3Mz)^2/2}\le12e^{-y^2/2+0.007s}.
$$
对 $0<l\le2z$ 有 $\Pr(X_l>3z)\le e^{-2.5s}$，由正态密度平移得 $\bar\Phi(v)/\bar\Phi(u)\le e^{-(v^2-u^2)/2}$，$v\ge u\ge0$。记 $m=\min(s,y^2/2)$，结合各函数至多为 3，
$$
 \max\{H(2z),\langle H\rangle_z\}\le15e^{-s+0.007s},\qquad
 \langle K\rangle_y\le27e^{-m+0.007s}\quad(y\le2z). \tag{2}
$$

## 2　平移至少 $T$ 时的下界

固定一条绝对相关为 $M$ 的边，以它的一端为起点 $i$。若 $x\ge T$，则另一端 $Y$ 的条件均值绝对值至少为 $\eta z$。分别按两个条件均值的符号定向，零均值任取。去均值后的二元高斯最小特征值至少为 $1-M-2M^2$，行列式至多为 1。在这两个残差的坐标中取矩形
$$
 [(1-\eta)z,(1-\eta)z+1/z]\times[z,z+1/z].
$$
这保证两项绝对值都至少为 $z$。由矩形上的密度下界，
$$
 H(x)\ge\frac{1}{7s}
 \exp\left[-s\,\frac{(1-\eta+1/s)^2+(1+1/s)^2}
                         {2(1-M-2M^2)}\right]
 \ge \frac{1}{7s}e^{-s+0.0205s}.
$$
又 $K_i^*$ 的事件包含 $|Y|\ge y$。在 $y\le2z$ 时让该项残差位于
$[y-\eta z,y-\eta z+1/z]$，其方差为 $1-M^2$，故
$$
 K(x)\ge \frac{1}{3z}\exp\left[-\frac{(y-\eta z+1/z)^2}{2(1-M^2)}\right]
 \ge\frac{1}{7s} e^{-y^2/2+0.0205s}.
$$
上两式的数值比较只需代入 $1/s\le1/990$ 及 $M\le10^{-3}$。后一式中令 $w=y/z$，则 $w^2/2-(w-\eta+1/s)^2/[2(1-M^2)]$ 在 $1\le w\le2$ 递增。

由于 $K\ge H$，对 $K$ 的两个界取大即可把后一式的 $y^2/2$ 换为 $m$。又 $e^{0.0135s}>189s$，在 $s=990$ 处用 $e^{0.0135s}>e^{13}>(8/3)^{13}$ 即足够，左侧除以 $s$ 后递增。由 (2)，所有 $x\ge T$ 满足
$$
 H(x)>\max\{H(2z),\langle H\rangle_z\},\qquad
 K(x)>\langle K\rangle_y\quad(y\le2z). \tag{3}
$$

## 3　两种中间门槛

若 $y\le2z$，把 [821 式 (1)](821-triple-excess.md) 的严格递增与 (3) 结合。在 [818 第 4 节](818-pooled-triples.md) 的截断期望比较中分别取 $(H,z)$ 和 $(K,y)$，即得
$$
 \langle H\rangle_y>\langle H\rangle_z,\qquad
 \langle K\rangle_b>\langle K\rangle_y .
$$
由 $K=H+L$ 得 (1)。

若 $y>2z$，在 $x\ge b$ 上由 821 和 (3) 知 $K(x)\ge H(x)\ge H(2z)$。在 $[3z/2,2z]$ 积分 821 式 (1) 的第三行，得
$$
 H(2z)-H(3z/2)\ge5\cdot10^{-7} M e^{-1.01s}.
$$
因 $\Pr(X_z\le3z/2)\ge1/2$ 且 $\Pr(X_z>2z)\le e^{-3s/2}$，有
$$
 H(2z)-\langle H\rangle_z
 \ge 2.5\cdot10^{-7} M e^{-1.01s}-3e^{-1.5s}.
$$
最后，在 $x\le2y$ 时单项正态尾界给出 $L(x)\le12e^{-(1-2M)^2y^2/2}$，超过 $2y$ 的截断尾概率至多 $e^{-3y^2/2}$。因此
$$
 \langle L\rangle_y\le15e^{-1.9s}.
$$
因 $M\ge0.99/s>1/(5s)$，只需 $e^{0.49s}>3.6\cdot10^8s$。在 $s\ge990$ 用 $e^{0.49s}\ge(0.49s)^6/720$ 即足够。于是 (1) 在第二种情形也成立。
