# 778　用二元 Simes 余量控制窄带上的密度差

2026-12-15。解析证明草稿，待独立复核。本组笔记研究多个相互独立的星形组。各组的旧项独立，新增项称为中心，组与组之间独立。目标是控制联合拒绝概率；[40](../001-050/40-independent-blocks.md) 说明只知道每组各自的 Simes 不等式是不够的。

## 1　记号

令 $G=2\bar\Phi,\ g=2\phi,\ z_v=G^{-1}(v),\ \ell(v)=1+\log(1/v)$。两个标准正态的相关取 $0\le r<1$，$\sigma=\sqrt{1-r^2}$。记它们双侧 p 值的联合分布函数为 $C_r$，相对于两个独立均匀 p 值的密度为 $f_r$。对任意正质量 $a\le M$，置 $w=a+M$。二元余量为
$$
 D_r(a,M)=C_r(a,w)+C_r(M,w)-C_r(w,w).
$$
这是 $w$ 减二元拒绝概率，见 [749](../744-761/749-single-pair.md)。以下 $w$ 充分小，常数均是绝对常数，除非另行注明。

记
$$
 H(x)=\Pr(|rx+\sigma N|\ge z),\qquad z=z_w,\quad X=z_a,\qquad
 P_r(a,w)=\min(1,r^2\ell(a)\ell(w))\,C_r(a,w)
$$
其中 $N$ 是标准正态。若 $\sigma z\ge1$，则
$$
 \boxed{\quad D_r(a,M)\ge c\,P_r(a,w)/\ell(w).\quad} \tag{1}
$$
若另有 $r\ge1/10$，右端可加强为 $c C_r(a,w)$。下面先证明这两个下界。

## 2　对条件尾概率的相对增量作下界

由单调性及 [757 第 1 节](../744-761/757-charging-pair.md)，
$$
 D_r(a,M)\ge a\int_0^1 [H(z_{va})-H(z_{vw})]\,dv .
$$
且 $C_r(a,w)\le C a H(X)$。为证后者，若 $\sigma z\le10$，则 $H(X)\ge\bar\Phi(10)$ 即足够。否则，对 $x\ge z$，令 $A=(z-rx)/\sigma$。正态风险率界 $\phi(A)/\bar\Phi(A)\le \max(A,0)+2$ 给出
$$
 (\log H)'(x)\le\frac r\sigma(\max(A,0)+2)
 \le z/2+2/\sigma\le0.7z .
$$
这里的风险率界对 $A\ge1$ 由 Mills 界成立，对其余值由风险率单调性及在 1 的上界得到。给定 $|N|\ge X$ 后，超出量的尾至多为 $e^{-Xu}$，对 $u\ge0$ 积分即得所需常数。

取 $v\in[e^{-1/32},1]$。由 Mills 界，$x_0=z_{vw}\le z+1/(32z)$，且 $x_1=z_{va}\ge X\ge z+1/(8z)$，最后一步利用 $a\le w/2$ 和在 $[z,z+1/(8z)]$ 上风险率至多 $2z$。在 $x_0\le x\le z+1/(8z)$ 上，
$$
 z-rx\ge(1-r)z-1/(8z)\ge (1-r)z/2 ,
$$
因为 $(1-r)z^2\ge1/2$。由 $H'(x)=(r/\sigma)\phi(A)(1-e^{-2rxz/\sigma^2})$ 和 $H(x)\le2\bar\Phi(A)$，
$$
 (\log H)'(x)\ge c r z\min(1,r z^2).
$$
若 $r z^2\ge1/8$，积分得 $\log(H(x_1)/H(x_0))\ge c r$。当 $r\ge1/10$ 时有固定正下界，否则至少为 $c'/z^2$。结合 $H(x_1)\ge H(X)$ 证明这一范围内的结论。

若 $0<r z^2<1/8$，令 $x_*=\min(X,1/(rz))$。在 $[x_0,x_*]$ 上有 $z-rx\ge z-1/z$，同一导数公式给
$$
 (\log H)'(x)\ge c r^2 z^2 x .
$$
若 $X\le2z$，则 $x_*^2-x_0^2$ 有固定正下界。若 $X>2z$，则 $x_*^2-x_0^2\ge c x_*^2$。所以两种情形均有
$$
 \log(H(x_1)/H(x_0))\ge c\,\min(1,r^2 z^2 X^2)/z^2 .
$$
由 $1-e^{-u}\ge c\min(u,1)$ 和 $z_p^2$ 与 $\ell(p)$ 在低尾部可比，得到 (1)。$r=0$ 直接成立。

## 3　窄带积分

固定区间 $I\subseteq[0,b]$，长度 $H_0>0$，$w\le b\le G(4)$。令 $h=\max(a,H_0)$。则在 $\sigma z_w\ge1$ 时，
$$
 \boxed{\qquad
 \int_{I\times[0,b]}|f_r-1|
 \le C \frac h a \frac b w\,\ell(w)\,D_r(a,M).
 \qquad} \tag{2}
$$
若 $r\ge1/10$，可去掉 $\ell(w)$。两个坐标可以互换。先说明更直接的界
$$
 \int_{I\times[0,b]}|f_r-1|
 \le C \min(1,r^2\ell(h)\ell(b))\,C_r(h,b). \tag{3}
$$
注意 $a\le w\le b$，故 $h\le b$。联合尾概率关于各边长分别为凹函数，因为条件尾概率不增。于是直接用 $|f_r-1|\le f_r+1$ 及 $C_r(h,b)\ge hb$ 可得 $2 C_r(h,b)$。

剩下只考虑 $r^2\ell(h)\ell(b)\le c_0$，其中 $c_0$ 是充分小的固定常数。对 $x=z_p,\ y=z_q$，
$$
 f_r(p,q)=\sigma^{-1}\exp[-r^2(x^2+y^2)/(2\sigma^2)]
                    \cosh(rxy/\sigma^2).
$$
因此 $|f_r-1|\le C r^2(1+x^2)(1+y^2)e^{2rxy}$，用 $\cosh u-1\le u^2 e^{|u|}$ 即可。这个上界对 $p,q$ 不增，积分可移到 $[0,h]\times[0,b]$。用
$$
 2rxy\le\sqrt{c_0}\left(x^2/\ell(h)+y^2/\ell(b)\right)
$$
及 [756 式 (3)](../744-761/756-pivotal-bands.md)，积分至多为 $C r^2 h b\,\ell(h)\ell(b)$，得 (3)。最后用 $C_r(h,b)\le(h/a)(b/w) C_r(a,w)$ 和第 1 节即得 (2)。

## 4　单独保留一对时的全表余量

设其他检验均为独立均匀项，所有质量和为 $\alpha$，记这张表的余量为 $d_r$。若 $\sigma z_w\ge2$，则 (2) 中 $D_r$ 可以直接换为 $d_r$，仍至多一个 $\ell(w)$，在 $r\ge1/10$ 时仍无此因子。

事实上按 [770 式 (3)](../770-777/770-root-moments.md) 消去其余项，得到的新质量在各自原值的 1 至 2 倍之间的概率至少 $1-2\alpha/(1-\alpha)$。此处及下文全表的 $\alpha$ 充分小。新小质量在 $[a,2a]$ 内，新总和在 $[w,2w]$ 内。因 $z_{2w}\ge z_w/2$，第 1 节可用。新的 $P_r$ 至少为原来的一个固定正倍数，来自分布函数单调性及 $\ell(2p)\ge c\ell(p)$。再用 [758 第 2 节](../744-761/758-star-logarithms.md) 的正权重至少为 $1-\alpha$。故 $d_r$ 也满足第 1 节的下界，完成证明。
