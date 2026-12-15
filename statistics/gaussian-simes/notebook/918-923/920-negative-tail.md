# 920　很大门槛下比较两种尾部平均的差

2026-12-15。解析证明草稿，附有限常数核验，待独立复核。取 $1/3\le r\le7/20$，三项相关均为 $-r$。用 [897](../897-903/897-triple-ratio.md) 的 $H,K_y$ 及尾部平均，$H$ 的门槛固定为 $z$。设
$$
  0<u<v<d<1,\quad b=G^{-1}(u),\quad y=G^{-1}(v),\quad
  z=G^{-1}(d)\ge3,\qquad t=\sqrt{(1-r)/(1+r)},\qquad
  A=\phi(tz)/z.
$$
将证
$$
 L(v)=\langle H\rangle_z-\langle H\rangle_y
                      \le \tfrac1{400}A\,\frac{d-v}{d}, \tag{1}
$$
$$
 J(u,v)=\langle K_y\rangle_b-\langle K_y\rangle_y
                      \ge \tfrac3{50}A\,\frac{v-u}{d}
                      \qquad(v\ge d/3). \tag{2}
$$
对 $v<d/3$ 仍有 $J(u,v)>0$，由 [897 第 3 节](../897-903/897-triple-ratio.md) 得到。常数由[程序](../checks/check_negative_extension.py)末段核验，见[输出](../results/negative-extension-checks.txt)。

## 1　三项同时达到 $z$ 的损失

若 $L(v)\le0$ 则 (1) 已成立。否则，$H$ 先减后增或单调递增，故在 $[z,y]$ 上最大值必在 $z$。若最大值在 $y$，则后面的所有值都不小于 $H(y)$，与 $L(v)>0$ 矛盾。因此
$$
         L(v)=\frac1d\int_z^y g(x)(H(x)-\langle H\rangle_y)dx
                           \le H(z)\frac{d-v}d .
$$

给定 $Z_1=z$，另外两项若有一项至少为 $z$，概率至多 $2\bar\Phi(z/t)$。若两项都至多为 $-z$，则和至多为 $-2z$。和的条件均值和方差分别为 $-2rz,2(1-r-2r^2)$，故后一事件的概率至多
$$
 \bar\Phi\left(\frac{\sqrt2(1-r)z}{\sqrt{1-r-2r^2}}\right)\le\bar\Phi(\sqrt2 z).
$$
这里 $(1-r)^2-(1-r-2r^2)=r(3r-1)\ge0$，又 $1/t\ge\sqrt2$。所以由 Mills 上界
$$
 H(z)\le3\bar\Phi(\sqrt2 z)
       \le A\,\frac3{\sqrt2}e^{-3z^2/4}< A/400 .
$$
这就证明了 (1)。

## 2　第二道绝对值门槛的条件导数

以下取 $v\ge d/3$。任取 $l$ 满足 $v/2\le G(l)\le v$，再取 $l\le x\le l+1/l$。由 $\lambda=g/G$ 满足 $s\le\lambda(s)\le s+1/s$，有
$$
 y^2-z^2\le2\log3,\quad l-y\le(\log2)/y,\quad
 l\le z+(\log6)/z<1.2z,\quad x-y\le1.7/y.
$$
最后两项用 $\log2<0.7,\ \log3<1.1$。写 $\sigma^2=1-r^2$。给定 $Z_1=x$ 后，$Z_2$ 在 $-y,+y$ 的密度分别为
$$
                  f_-=\phi((y-rx)/\sigma)/\sigma,\qquad
                  f_+=\phi((y+rx)/\sigma)/\sigma .
$$
因为 $r x/y\le(7/20)(1+1.7/9)<1$ 且 $x\ge y$，
$$
              f_-\ge\phi(ty)\ge\phi(tz)/\sqrt3,\qquad
              f_+/f_-=e^{-2rxy/\sigma^2}\le e^{-27/4}<0.002 .
$$
在负端点再给定 $Z_2=-y$ 后，第三项的条件均值绝对值为 $r(x-y)/(1-r)\le (7/13)(1.7/3)<0.31$，方差至多为 1。故其绝对值小于 $z$ 的概率大于 $1-G(2.6)>0.98$。

用 897 式 (4)，只保留第二个积分，即门槛为 $y$ 且第三项绝对值低于 $z$ 的边界。第一个积分非负，因为第三项绝对值至多为 $y\le x$。合计两个标签，得
$$
              K_y'(x)\ge 2r(0.98 f_--f_+)>0.36\,\phi(tz). \tag{3}
$$

## 3　尾部平均与门槛间距

利用 $K_y$ 在 $[y,\infty)$ 递增，交换非负积分的顺序，有
$$
 \langle K_y\rangle_l-K_y(l)=\int_l^\infty K_y'(x)\frac{G(x)}{G(l)}\,dx .
$$
对 $x\in[l,l+1/l]$，积分 $\lambda(s)\le s+1/s$ 得
$$
             G(x)/G(l)\ge \exp(-1-3/(2l^2))\ge e^{-7/6}>0.30 .
$$
所以 (3) 给出 $\langle K_y\rangle_l-K_y(l)\ge0.36\cdot0.30 A/1.2$。

最后固定 $K_y$，对 $q=G(l)$ 求尾部平均的导数，得
$$
 J(u,v)=\int_u^v
     [\langle K_y\rangle_{G^{-1}(q)}-K_y(G^{-1}(q))]\frac{dq}{q}.
$$
只取 $[\max(u,v/2),v]$，该区间对 $dq/q$ 的积分至少为 $(\log2)(v-u)/v$。这是因为 $u\ge v/2$ 时 $-\log(u/v)\ge1-u/v$，其余情形积分为 $\log2$。由 $\log2>0.69$ 和 $v\le d$ 即得 (2)。
