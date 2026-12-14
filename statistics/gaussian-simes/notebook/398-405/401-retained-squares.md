# 401　可保留权重上的相关平方和必须消失

2026-12-14。局部解析证明草稿，待独立复核。接 [398](398-retained-labels.md) 至 [400](400-early-counts.md)。下述条件含对角，不按 $\beta$ 重新归一化。

## 1　结论

设 $m\to\infty$，满足 [399 式 (1)](399-subset-gain.md) 的 $\log M=o(\log m)$。显著性水平属于 $(0,1)$ 内固定闭区间。若 $F_R(\alpha)/\alpha\to1$，则对固定 $K\ge1$，任意 $s\to\infty,\ s\le T=\log m$，以及任意在 $(s,K)$ 下可保留的权重 $\lambda$，都有
$$
 \boxed{\quad s^2\sum_{i,j}\lambda_i\lambda_j R_{ij}^2\longrightarrow0 .\quad}\tag{1}
$$
反之，若能选定这些参数使左侧有固定正下界，则序列上存在 $c>0$，使充分靠后的系统在整个水平区间满足 $F_R(\alpha)\le(1-c)\alpha$。这是因为若无此余量，由 [394](../390-397/394-uniform-ratio.md) 必有比值趋于 1 的子列。这里的反证只给充分条件，并未断言从 (1) 就能推出比值趋于 1。

## 2　排除依靠极少数大投影取得正下界

取任意半正定 $D$ 满足 $\operatorname{tr}(D^2)=1$，记
$$
 X=Y^\top D Y-\operatorname{tr}D,\quad
 b_i=a_i^\top D a_i,\qquad u_i=s b_i .
$$
有 $\mathbb E X=0,\ \mathbb E X^2=2$，且 $D^2\preceq D$。对所有 $A\ge 4$ 和充分大的 $s$，有绝对常数 $C$ 使
$$
 \sum_{u_i>A}\lambda_i\le C(K+1)/A^2,\qquad
 \sum_{u_i>A}\lambda_i u_i\le 2C(K+1)/A .\tag{2}
$$
给定 $Z_i=x$，写 $Y=x a_i+V$，$V$ 为正交补标准高斯。此时
$$
 X=(x^2-1)b_i + (V^\top D V-\mathbb E V^\top D V)
     +2x\langle V,D a_i\rangle .
$$
后二项的四阶矩分别至多为 60 和 $48 x^4 b_i^2$。第一项估计用压缩后的特征值平方和至多 1 及独立中心卡方和的四阶矩。第二项用线性高斯变量方差至多 $4x^2b_i$。若 $|x|\ge z(s)$，则 $x^2\ge s$ 对充分大的 $s$ 成立。若还有 $u_i>A$，则 $(x^2-1)b_i-A/4\ge x^2b_i/2$，故四阶矩界给
$$
 \Pr(X\le A/4\mid Z_i=x)\le C/A^2 .
$$
在第 398 篇的定义中，对 $X\le A/4$ 的积分以各个 $f_i$ 代替 $d_i$，对 $X>A/4$ 的积分合计用 $K\Pr(X>A/4)\le32K/A^2$。相加得第一式。第二式用 $A$ 乘第一式再加从 $A$ 到无穷的尾积分。未假设 $d_i$ 在条件化后仍与正交补独立。

## 3　用较早的计数检测二次型

取 $t=s/2$。条件正态尾的分部积分给
$$
 \mathbb E[H_t^\lambda X]
 =z(t)R_{\rm haz}(z(t))\sum_i\lambda_i b_i
 \ge \frac12\sum_i\lambda_i u_i ,\qquad
 R_{\rm haz}(x)=\phi(x)/\bar\Phi(x).
 \tag{3}
$$
其中用 $z(t)^2\ge t$。对 $u_i\le A$ 的子集记 $\lambda_i'=\lambda_i$，其余为零。它仍然可保留。由 400 式 (2)，$\mathbb E|H_t^{\lambda'}-\sum_i\lambda_i'|\to0$。

对每个固定 $A$，$\mathbb E[H_t^{\lambda'} X^2]\le C(1+A)^2$。确实给定 $Z_i=x$ 后，由第 2 节的分解，二阶矩至多 $C(1+x^4b_i^2)$。在 $|Z_i|\ge z(t)$ 下，$|Z_i|$ 与 $z(t+E)$ 同分布，其中 $E$ 是单位指数变量，且 $z(t+E)^2\le2(t+E)$。因 $b_i\le A/s$，取平均即得。由 Cauchy 不等式
$$
 |\mathbb E[H_t^{\lambda'} X]|^2
 \le\mathbb E|H_t^{\lambda'}-\textstyle\sum_i\lambda_i'|\,
 \mathbb E[(H_t^{\lambda'}+\textstyle\sum_i\lambda_i')X^2]\longrightarrow0 .
$$
在 (3) 中改用 $\lambda'$，再由 (2) 令 $A\to\infty$，可知 $\sum_i\lambda_i u_i\to0$。

最后令 $P=\sum_i\lambda_i a_i a_i^\top$，在 $P\ne0$ 时取 $D=P/\sqrt{\operatorname{tr}(P^2)}$。此时
$$
 \sum_i\lambda_i u_i=s\sqrt{\operatorname{tr}(P^2)}
 =s\sqrt{\sum_{i,j}\lambda_i\lambda_j R_{ij}^2}.
$$
$P=0$ 时该式两端都为零，于是得到 (1)。
