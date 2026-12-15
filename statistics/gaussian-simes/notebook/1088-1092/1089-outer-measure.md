# 1089　只有加上另一组才越过门槛的区域

2026-12-15。解析证明草稿，待独立复核。沿用 [1088](1088-weak-bridge.md)。以下只需 $\delta\le10^{-5}$。固定第 $i$ 行与组外符号 $\epsilon$。为控制另一组引起的变化，引入非负测度
$$
 d\nu=\mathbf1_{\{a\le y\le x\}}
          g(x)\frac{g(y)}{G(y)^2}\,dx\,dy\,d\gamma(U),
$$
其中 $\gamma$ 为标准高斯残差的分布。$\nu$ 的总量可以无穷大。下面只对特定的差集作估计。

## 1　按要求达到的质量分层

令
$$
   A_0=\{Q_0(x)\ge G(y)\},\quad A=\{Q_\epsilon(x)\ge G(y)\},
       \quad A^+=\{Q_\epsilon^+(x)\ge G(y)\}.
$$
有 $A_0\subseteq A\subseteq A^+$。记 $B=A\setminus A_0,\ B^+=A^+\setminus A_0$。因为 $\int_a^x \mathbf1_{\{q\ge G(y)\}}g(y)G(y)^{-2}\,dy$
对 $0\le q\le\alpha$ 等于 $1/G(x)-1/\max(q,G(x))$，故
$$
     \mathbb E[f(Q)-f(Q^+)]\le
                  \sum_{\epsilon=\pm1}\nu(A^+\setminus A). \tag{1}
$$
事实上 $Q>0$ 时，$Q^+\ge Q\ge G(x)$，对两种符号的并集使用指标之差的上界。$Q=0$ 时左边的被积量非正，直接取零。这里的求和只对两个符号，不涉及组内项数。

## 2　区间 $a\le x\le4s$

取 $T=4s$，记
$$
 Z_j'=\min(T,|V_j|+\delta T),\qquad
 R=\sum_{j\in D'}\alpha w_j
              \frac{\mathbf1_{\{Z'_j\ge a\}}}{G(Z'_j)}.
$$
在 $x\le T$ 时，若 $Q_\epsilon^+(x)>0$，令 $q$ 为此质量，$z=G^{-1}(q)\le x$。其组外入选成员均有 $Z'_j\ge z$，故它们的质量之和至多为 $q R$。

固定 $U$。对 $y$ 先积分，$B^+$ 对应的差为
$$
      H(x)-\frac1{\max(G(x),Q_\epsilon^+(x))},
             \qquad H(x)=\frac1{\max(G(x),Q_0(x))}.
$$
若 $R\le1/2$，置 $b=-\log(1-R)/(c\lambda(a))\le 1.1 R/s$。当 $q>0$ 时，把 $x$ 提高到 $x+b$，只保留本组成员。这些成员仍含 $i$，质量至少为 $(1-R)q$，投影增加量至少为 $cb$。所需门槛增量至多为 $cb$，故 $Q_0(x+b)\ge(1-R)q$。于是上面的差至多为
$$
        [H(x)-H(x+b)]_+ + 2R/G(x) .
$$
实际有 $1/q\ge(1-R)H(x+b)$ 且 $H(x+b)\le 2/G(x)$。若 $q=0$，原差为零。

令 $X_0$ 为 $Q_0$ 首次非零的位置。在 $X_0$ 前 $H=1/G$ 递增，之后 $H=1/Q_0$ 不增。由此
$$
       \int_a^T g(x)[H(x)-H(x+b)]_+\,dx\le 2b\lambda(T).
$$
在 $x<X_0$ 部分只需长至多为 $b$ 的区间，且 $gH\le\lambda(T)$。在 $X_0\le x\le T$ 部分将 $g(x)$ 放宽为 $g(X_0)$，积分差由平移抵消后至多为 $bH(X_0)$，再用 $H(X_0)\le1/G(X_0)$。若 $X_0>T$，第二部分为空。此式包括 $H$ 的全部跳跃。

由 $\lambda(T)\le4.25s$，$\int_a^T\lambda(x)dx\le (T^2-a^2)/2+\log(T/a)<7s^2$，整个差乘 $g$ 的积分至多为 $24 R s^2$。若 $R>1/2$，直接用 $7s^2$ 也足够。

对 $a\le u\le T$，残差方差不超过 1，故
$$
 \frac{\Pr(Z_j'\ge u)}{G(u)}
   \le\frac{G(u-\delta T)}{G(u)}
   \le e^{\delta(T^2+1)} .
$$
用 $1/G(a)$ 处的起始值及 $(1/G)'$ 逐层积分，得到
$$
 \mathbb E R\le \alpha e^{\delta(T^2+1)}(1+7s^2)
                      \le 0.5 s^2 e^{-1.90t}.
$$
最后一步用 $\alpha\le G(1.95)e^{-1.95^2t/2}<0.052e^{-1.90125t}$。因此
$$
             \boxed{\quad \nu(B^+,\ x\le4s)\le12s^4e^{-1.90t} .\quad} \tag{2}
$$

## 3　其余部分

对每个整数 $n\ge4$，有
$$
             \boxed{\quad \nu(A_0^c,\ x\ge ns)\le7 e^{-0.38 n^2s^2} .\quad} \tag{3}
$$
事实上，给定 $x,U$，$A_0^c$ 的 $y$ 积分至多为 $H(x)$。当 $Q_0(x)\ge\alpha g_D/2$ 时 $H(x)\le6/\alpha$。这一部分的积分至多为 $6G(ns)/G(a)\le6 e^{-0.38 n^2s^2}$，因为 $(1-1.95^2/16)/2>0.38$。

否则用 $H(x)\le1/G(x)$。按 1088 式 (3)，该部分的概率至多为 $2\bar\Phi(1.525x)\le e^{-x^2}$，因 $x\ge4s$。由 $\lambda(x)\le1.1x$，该部分对 $\nu$ 的贡献至多 $0.55e^{-n^2s^2}$。两部分相加得 (3)。
