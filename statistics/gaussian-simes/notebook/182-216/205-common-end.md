# 205　用同一个局部首次成功位置限制所有较早的额外份额

2026-12-13。解析证明草稿，待独立核查。重新估计 [176](../142-181/176-band.md) 式 (5) 的第一项。这里保留原始的硬门槛。各个原始成功质量虽然可能完全不同，对一个给定的参考项和残差却都使用同一个局部首次成功位置。

## 1　结论

沿用 176 的归一化正权重 $w_j$、$G=2\bar\Phi$、$g=2\phi$、$R=g/G$、$a=G^{-1}(\alpha)$。设 $a\ge2$，选任意确定的 $U\ge a$，取 $c=U^{-2}$。固定参考项 $i$，用其绝对投影 $x$ 和正交残差 $V$ 表示全部绝对投影为 $|r_jx+V_j|$，$r_j=|\rho_{ij}|$。只用 $r_j\ge c$ 的项和正向投影执行 176 的局部规则。它在给定 $V$ 后首次选中 $i$ 的位置为 $X$。

记 $S(x)$ 为原双侧最大成功集合，$q(x)=w(S(x))$。写
$$
C_U(V)=\int_{\{a\le x\le U,\ x<X,\ i\in S(x)\}}
\frac{g(x)}{\alpha q(x)}\,dx .
$$
若 $C(V)$ 表示上式去掉 $x\le U$ 的限制，则有绝对常数 $K$ 使
$$
\boxed{\quad
\mathbb E C_U\le K\alpha U^2(1+\log(1/\alpha)),\qquad
\mathbb E C\le \mathbb E C_U+\int_U^\infty R(x)P(X>x)\,dx .
\quad} \tag{1}
$$
176 式 (5) 在相同 $c$ 下给出的第一项为 $K\alpha(1+U^2)U^2$。这里在 $U$ 远大于 $a$ 时改进其增长阶。

## 2　一个残差上确界控制被删掉的质量

令
$$
M=\sup_{y\ge0}\frac{\sum_j w_j\mathbf1_{\{|V_j|\ge y\}}}{G(y)}.
$$
由 [189 式 (3)](189-log-scales.md)，$P(M\ge t)\le\min(1,e/t)$。使用的是 [12](../001-050/12-ramps.md) 的 $e$ 倍概率界，零残差也可用另加的标准正态的绝对值支配。

对积分中的一个 $x$，记 $q=q(x)$，$z=G^{-1}(\alpha q)$，则 $a\le z\le x\le U$。只保留 $S(x)$ 中 $r_j\ge c$ 且 $r_jx+V_j\ge z$ 的项，质量为 $q_+$，包括 $i$。任何被删除的项都满足 $|V_j|\ge z-1/U$。确实，若 $r_j<c$ 则 $r_jx\le 1/U$，其余被删的项有 $V_j\le-z$。由 $R$ 递增且 $R(U)\le U+1/U$，
$$
q-q_+\le M G(z-1/U)\le e^2 M G(z),\qquad
(q-q_+)/q\le e^2\alpha M . \tag{2}
$$
这个 $M$ 不随 $x,z$ 或 $q$ 改变。

先看 $e^2\alpha M\le1/2$。令 $z_+=G^{-1}(\alpha q_+)$，则
$$
z(z_+-z)\le \log(q/q_+)\le 2e^2\alpha M.
$$
把 $x$ 提高 $(z_+-z)/c$ 即能使保留部分在局部规则下成功。由此得到
$$
z(X-x)\le L,\qquad L=2e^2\alpha M U^2 . \tag{3}
$$

## 3　把所有位置直接合在一起

积分密度总有
$$
g(x)/G(z)=R(z)e^{-(x^2-z^2)/2}\le 2x\, e^{-(x^2-z^2)/2}.
$$
当 $x\le2z$，由 (3) 有 $x(X-x)\le2L$。若 $x\le X/2$，则 $x^2\le2L$。若 $x>X/2$，则 $X^2-x^2\le6L$。因此所有这样的 $x$ 在 $x^2$ 坐标中都落在 $[0,2L]$ 与 $[X^2-6L,X^2]$ 的并内。密度按 $2x$ 积分，合计至多 $8L$，无需按 $z$ 分档。

当 $x>2z$ 时 $x>2a$，积分至多
$$
\int_{2a}^\infty 2x e^{-3x^2/8}\,dx=\tfrac83 e^{-3a^2/2}.
$$
最后，若 $e^2\alpha M>1/2$，直接用 $\int_a^U 2x\,dx\le U^2$。结合两种情形，对每个残差有
$$
C_U(V)\le 16e^2 U^2\min(1,\alpha M)+\tfrac83 e^{-3a^2/2}.
$$
由尾积分 $\mathbb E\min(1,\alpha M)\le e\alpha(1+\log(1/\alpha))$，且 $e^{-3a^2/2}\le K\alpha$，得到 (1) 第一式。对 $x>U$ 用 $g(x)/G(z)\le R(x)$ 即得第二式。

## 4　用每一行自己的截断点

因为单项成功，$X\le U_i=G^{-1}(\alpha w_i)$。在该行取 $U=U_i$，则 (1) 的尾积分为零。由 176 式 (1) 丢掉局部节省量，
$$
\frac1\alpha \mathbb E\frac{\mathbf1_{\{i\in S\}}}{w(S)}
\le 1+K\alpha(1+\log(1/\alpha))\log(1/(\alpha w_i)).
$$
这里用了 $U_i^2\le 2\log(1/(\alpha w_i))$。空集时分式定义为零。设 $\mathcal H=\sum_i w_i\log(1/w_i)$，相加即得
$$
\boxed{\quad
F/\alpha\le 1+K\alpha(1+\log(1/\alpha))(\log(1/\alpha)+\mathcal H).
\quad} \tag{4}
$$
等权时 $\mathcal H=\log m$。对极大项数可与 [200](200-constants.md) 的一致上界取小。下一步将局部节省量保留给一部分行，只对其余行使用本节的估计。
