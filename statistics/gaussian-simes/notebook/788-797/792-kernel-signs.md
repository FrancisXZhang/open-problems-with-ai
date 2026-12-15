# 792　使负部分小于正部分的三分之一

2026-12-15。解析证明草稿，待独立复核。为了把 [790](790-weighted-boundary.md) 用到一条边两端各自还有邻居的情况，需要分别估计 [788](788-shifted-kernel.md) 中 $D$ 的正负部分。写 $D_+=\max(D,0),\ D_-=\max(-D,0)$。

## 1　命题

取 $u\ge v>0$。给定非负随机变量 $Y$，以及满足
$$
 a>0,\qquad a^2\le3/11,\qquad 0\le az\le u/2
$$
的参数 $a,z$。令 $X_z$ 为标准正态条件于不小于 $z$ 的变量。假设对所有非负不减凸函数 $f$（至多二次增长）有
$$
 \mathbb E f(Y)\le \mathbb E f(a X_z) . \tag{1}
$$
则
$$
 \boxed{\qquad 3\mathbb E D_-(Y)<\mathbb E D_+(Y),\qquad
 4\mathbb E D_-(Y)<\mathbb E|D(Y)| .\qquad} \tag{2}
$$
若 $Y=0$ 几乎必然，两式直接成立。以下用 [789 式 (3)](789-truncated-shift.md) 的 $\lambda(z)$ 界。若 $0\le az\le t/2$ 且 $t\ge1$，则
$$
 \frac{a\lambda(z)}t
 \le \frac14+\frac12\sqrt{\frac14+\frac{12}{11}}<\frac56. \tag{3}
$$

## 2　当 $u\le1$

由 788 式 (1)，以 $e^{-1/2}D(0)$ 为单位，正部期望至少为 $1-\mathbb E Y^2$，负部期望至多为 $\mathbb E (Y^2-1)_+$。取 (3) 的 $t=1$，
$$
 \mathbb E Y^2\le a^2+(az)a\lambda(z)\le3/11+5/12.
$$
令 $B=1/a$，则 $z\le B/2$。对负部用 (1)，再对 $B$ 用 Mills 下界，
$$
 \begin{aligned}
 \mathbb E(Y^2-1)_+
 &\le\frac{a\phi(B)-(1-a^2)\bar\Phi(B)}{\bar\Phi(z)}\\
 &\le\frac{2a^2}{1+a^2}\,a\lambda(z)e^{-(B^2-z^2)/2}
 \le\frac37\frac56 e^{-11/8}.
 \end{aligned}
$$
最后用 $B^2-z^2\ge3B^2/4\ge11/4$。因 $e^{11/8}>7/2$，三倍负部上界小于 $15/49<1-3/11-5/12$。指数下界用三次 Taylor 多项式即足够。

## 3　当 $u\ge1$

取 $t=u$，$U=u/a$，$M=\lambda(z)/U<5/6$。由 (1) 得 $\mathbb E Y/u\le M$。如 789 第 3 节，有
$$
 r:=\mathbb E(Y/u-1)_+
 \le \frac{M}{1+U^2}\exp(-(U^2-z^2)/2)
 \le \frac5{28}\exp(-11u^2/8),
$$
由 $U^2\ge11u^2/3$ 及 $z\le U/2$。用 788 式 (2)，以 $e^{-u^2/2}D(0)$ 为单位，正部期望至少为 $1-M+r$，负部期望至多为 $e^{u^2}r/2$。因此只需证明
$$
 (3e^{u^2}/2-1)r<1/6 .
$$
设 $x=u^2\ge1$。函数 $e^{-3x/8}(3/2-e^{-x})$ 在该区间递减，因为导数符号为 $22e^{-x}-9<0$。又 $e^{-3/8}<7/10$，$e^{-1}>1/3$。故左侧小于
$$
 \frac5{28}\frac7{10}\left(\frac32-\frac13\right)<\frac16 .
$$
这给出 (2) 的第一式，加上负部期望即得第二式。上述证明只对 $y,y^2,(y^2-1)_+,(y/u-1)_+$ 四种函数使用了 (1)。
