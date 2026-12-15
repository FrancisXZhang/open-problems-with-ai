# 1064　用正向规则的入选时刻控制份额余量

2026-12-15。解析证明草稿，待独立复核。沿用 [1063](1063-first-level.md) 的逐行定义。固定第 $i$ 行，假定 $0<c<1,\ r_j\ge c$。只对这一行作条件分析。写
$$
 \sigma=\sqrt{1-c^2},\qquad v=c/\sigma,\quad
 \eta=(1-c)/\sigma,\qquad L(t)=\Pr(X\le t).
$$
$b$ 是 $X$ 的任意中位数，$a\le b\le G^{-1}(\alpha w_i)$。令 $I(l)=\phi(\Phi^{-1}(l))$，两端取零，$\phi_0=\phi(0)$。取 $0<a_0\le a$，引入
$$
      k_0=\sigma\lambda(a_0),\qquad
      K=2\phi_0 v\frac{k_0}{\lambda(k_0)}.
$$
本篇把 [176 第 2 节](../142-181/176-band.md) 的中位数控制写成显式常数，并在中位数大时给出额外的下界。

## 1　按每道门槛的入选事件积分

由 $p=G(X)/\alpha$，有
$$
 \Delta=\int_X^\infty\frac{g(x)}{\alpha}
          \left(\frac1p-\frac1{Q(x)}\right)\,dx .
$$
用 $\int_p^{Q(x)} h^{-2}dh$ 表示括号。在 $x\ge X$ 时有 $G(x)/\alpha\le p$。当 $x\ge t,\ h=G(t)/\alpha$ 时，
$$
    \mathbf1_{\{Q(x)\ge h\}}-\mathbf1_{\{X\le t\}}
          =\mathbf1_{\{Q(x)\ge h,\ X>t\}}.
$$
因为 $X\le t$ 等价于 $Q(t)\ge h$。右边当 $x<X$ 时为零。故换元 $h=G(t)/\alpha$ 并交换两个非负积分后得到
$$
 D=\int_a^\infty\lambda(t)
       \int_t^\infty\frac{g(x)}{G(t)}
          \big[\Pr(Q(x)\ge G(t)/\alpha)-L(t)\big]\,dx\,dt . \tag{1}
$$
可能的等号 $h=p$ 不影响积分。固定 $t$ 时只跟踪质量至少为 $G(t)/\alpha$ 的事件。

## 2　沿 $x$ 增大的高斯测度

固定 $t$，记上式事件在残差空间的集合为 $E_x$，记其高斯测度为 $l(x)$。它是有限个闭多面体的并。对 $x\ge t,\ u>0$，$E_{x+u}$ 包含 $E_x$ 的半径 $vu$ 的开邻域。事实上每个成员的投影增加 $r_j u$，而残差位移使之减少至多 $\sigma_j v u\le r_j u$。因此在一个点成功的集合，在扩张后的相应位置仍成功。这对 $\sigma_j=0$ 也成立。

由此
$$
       l(t+s)\ge\Phi\big(\Phi^{-1}(L(t))+vs\big)\qquad(s\ge0). \tag{2}
$$
给出从 [1049 第 2 节](../1046-1062/1049-member-perimeter.md) 到此式的细节。对闭多面体并 $E$ 用 [1054 式 (2)](../1046-1062/1054-relative-perimeter.md) 和 $f_\delta=[1-\operatorname{dist}(\cdot,E)/\delta]_+$。有 $\int I(f_\delta)d\gamma\to0$。梯度积分至多为开 $\delta$ 邻域相对 $E$ 新增的质量除以 $\delta$。所以新增质量除以 $\delta$ 的下极限至少为 $I(\gamma(E))$。取 $E=E_x$，$\delta=vu$，得 $l'(x)\ge v I(l(x))$ 在单调函数 $l$ 可微处成立。若 $0<l(t)\le l(t+s)<1$，则 $\Phi^{-1}(l(x))$ 的导数几乎处处至少为 $v$。单调函数在区间上的总增量至少为其导数积分，故 (2) 成立。其余情形直接成立。这个证明没有对 $X$ 的分布作无原子假设。

当 $0<L(t)\le1/2$，由 (2) 的增量积分形式，
$$
 l(t+s)-L(t)\ge I(L(t))\,v\int_0^s e^{-v^2u^2/2}\,du .
$$
这是因为 $\Phi^{-1}(L(t))\le0$。当 $L(t)\ge1/2$，可用 $2\phi_0(1-L(t))$ 代替 $I(L(t))$。理由是对固定 $s$，函数
$$
     y\longmapsto\Phi(\Phi^{-1}(y)+vs)-y
$$
为凹函数，导数为 $\exp(-vs\Phi^{-1}(y)-v^2s^2/2)-1$。在 $[1/2,1]$ 用端点连线即可。两端退化情形下用零。由 $I$ 凹，$I(y)\ge 2\phi_0\min(y,1-y)$。

## 3　对 $s$ 积分

将上一节的不等式代入 (1)，每个 $t$ 处，乘在 $I(L(t))$ 或替代量前面的系数至少为
$$
  v\lambda(t)\int_0^\infty\frac{G(t+u)}{G(t)}
                                    e^{-v^2u^2/2}\,du
    \ \ge\ v\int_0^\infty e^{-y-y^2/(2k_0^2)}\,dy
    \ =\frac{K}{2\phi_0}.
$$
第一个积分由交换 $s=x-t$ 和 $u$ 得到。第二步用 $\lambda'<1$，故尾比至少为 $\exp(-u\lambda(t)-u^2/2)$。再用 $y=u\lambda(t)$ 和 $1+v^2=\sigma^{-2}$。最后一步用 [962](../961-967/962-paired-density.md) 中的正态尾积分表示。$\lambda'<1$ 可由截断正态方差直接验证，见 [1050 第 2 节](../1046-1062/1050-four-strong.md)。

对任意中位数 $b$，在 $t<b$ 处有 $L(t)\le1/2$，在 $t>b$ 处有 $L(t)\ge1/2$。于是得到两个分别可用的下界，
$$
  \boxed{\quad D\ge K\mathbb E|X-b|,\qquad
          D\ge\frac{K}{2\phi_0}\int_a^b I(L(t))\,dt .\quad} \tag{3}
$$
第一式使用 $\mathbb E|X-b|=\int_a^\infty\min(L(t),1-L(t))dt$。第二个下界在中位数偏大时尤其有效。使用它时，首式已经计入的部分不能再加一次。

## 4　在给定门槛处得到 $L$ 的下界

令 $M(t)=\sum_j w_j\mathbf1_{\{Y_j(t)\ge t\}}$，其中必有 $i$。如 $M(t)\ge G(t)/\alpha$，全部这些成员一起成功，故 $X\le t$。另一方面 $M(t)\le1$。每项超过门槛的概率在 $r_j<1$ 时为 $\bar\Phi(t\sqrt{(1-r_j)/(1+r_j)})$，$r_j=1$ 时为 1。只用期望得到
$$
             L(t)\ge\mathbb E M(t)-G(t)/\alpha
                   \ge\bar\Phi(\eta t)-G(t)/\alpha . \tag{4}
$$
式 (3)、(4) 不含项数，也不需估计条件残差的联合密度。
