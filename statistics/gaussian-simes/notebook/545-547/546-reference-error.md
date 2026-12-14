# 546　对任意秩的检验，用有限个参考方向给出显式误差界

2026-12-14。解析证明草稿，待独立复核。这个比较允许任意多个方向，无最小单项权重要求。它用来把 [545](545-equiangular.md) 的严格余量转成有数值半径的邻域，也可以用于其他有严格余量的有限表。

## 1　命题

在同一个有限维标准高斯向量 $Y$ 上，原检验 $X_i=u_i^\top Y$，参考检验 $C_j=c_j^\top Y$，全部方向为单位向量。原表正权重 $w_i$ 合计 1。每项归入一个非空组，组号 $j(i)$，组重 $W_j=\sum_{i:j(i)=j} w_i$。各项翻号后满足
$$
 \|u_i-c_{j(i)}\|\le \delta,\qquad 0<\delta<1.
$$
记 $G(x)=2\bar\Phi(x)$，$g=2\phi$，$z_t=G^{-1}(t)$。水平 $0<\alpha<1$，$a=z_\alpha$。选 $0<q<1,\ 0<h<a$，写
$$
 L=z_{\alpha q},\quad B=\max_j z_{\alpha W_j},\quad
 \rho_0=1-\delta^2/2,\quad \beta=\rho_0-B/L .
$$
要求 $\beta>0$。记 $F_*$ 为放宽的参考事件概率，即存在非空组号集合 $J$ 使
$$
 |C_j|\ge z_{\alpha\min(1,W(J)+q)}-h
 \quad(j\in J),\qquad W(J)=\sum_{j\in J} W_j .
$$
则原表双侧 Simes 误报率满足
$$
 \boxed{\quad F\le F_*+\frac{G(h/\delta)}{q}
     +\alpha(1+L^{-2})\frac{\delta^2}{2\beta^2}
                   \exp\left(-\frac{\beta^2 L^2}{2\delta^2}\right).\quad} \tag{1}
$$
各组间和组内的剩余相关性任意。所有项数均有限，但界不随项数增长。

## 2　总质量大于 $q$ 的成功集合

称 $|X_i-C_{j(i)}|>h$ 的项为偏差大的项。差的标准差至多 $\delta$，故这类项的期望总质量至多 $G(h/\delta)$，总质量超过 $q$ 的概率至多 $G(h/\delta)/q$。

排除以上例外。若原成功集 $S$ 质量大于 $q$，删去其中偏差大的项，余下非空。用 $J$ 收集余下各项所代表的组。由于 $W(J)\ge w(S)-q$，每组至少有一项见证
$$
 |C_j|\ge z_{\alpha w(S)}-h\ge z_{\alpha\min(1,W(J)+q)}-h .
$$
所以发生放宽的参考事件。

## 3　任意小质量的成功集合

记放宽的参考事件为 $E_*$。在其补集上，由单组门槛可知所有 $|C_j|<B$。若有 $0<w(S)\le q$ 的原成功集，则令 $p_i=G(|X_i|)$，有
$$
 \alpha\sum_i\frac{w_i}{p_i}\,
    \mathbf1_{\{|X_i|\ge L,\ |C_{j(i)}|<B\}}\ge1 .
$$
这是因为对每个 $i\in S$ 有 $p_i\le\alpha w(S)$。因此只需在各项上分别对带截断的倒数求期望。没有使用最小成功质量。

固定 $i$，写 $\rho=\langle u_i,c_{j(i)}\rangle\ge\rho_0$。条件于 $|X_i|=x\ge L$，利用对称性取正号，相应参考值的条件均值为 $\rho x$，条件标准差至多 $\delta$。若标准差为零则落在 $(-B,B)$ 的概率为零。否则由于 $\rho x-B\ge\beta x$，该概率至多
$$
 \bar\Phi(\beta x/\delta)\le \tfrac12\exp(-\beta^2 x^2/(2\delta^2)).
$$
最后一个不等式由正态尾积分中把积分变量平移 $\beta x/\delta$ 得到。又 $g(x)/G(x)\le x+1/x$，因为一次分部积分给出 $G(x)\ge g(x)/x-G(x)/x^2$。故单项期望（不含 $\alpha w_i$）至多
$$
 \int_L^\infty\frac{g(x)}{2G(x)}e^{-\beta^2x^2/(2\delta^2)}\,dx
 \le \frac{1+L^{-2}}2\int_L^\infty x e^{-\beta^2x^2/(2\delta^2)}\,dx
 =(1+L^{-2})\frac{\delta^2}{2\beta^2}e^{-\beta^2L^2/(2\delta^2)}.
$$
加权求和即为 (1)。若省去对参考坐标的限制，单项的逆 p 值期望将发散。

## 4　只有普通参考检验上界时

记 $W_{\min}=\min_j W_j$。若
$$
 \alpha'=\alpha+\frac{\alpha q+h\,g(a-h)}{W_{\min}}<1,
$$
则 $F_*\le F_{\rm ref}(\alpha')$，右侧用原始参考门槛和水平 $\alpha'$。因为对任意 $z\ge a$ 有 $G(z-h)\le G(z)+h g(a-h)$，且 $W(J)\ge W_{\min}$。例如当参考表为第 545 篇的三条直线时，可以直接代入其显式上界。[547](547-three-clusters.md) 的数值例子则直接计算 $F_*$，保留不同集合各自的放宽量。
