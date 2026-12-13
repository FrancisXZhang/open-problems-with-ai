# 203　用每一对的绝对相关估计局部规则节省的份额

2026-12-13。解析证明草稿，待独立复核。只用 [176](../142-181/176-band.md) 的局部规则及其中的式 (1) 至 (3)，以及 [202](202-moving-tilt.md)。推到整个检验的步骤另见 [204](204-pair-bound.md)。

## 1　命题与中位数的范围

固定一个参考下标 $i$，$a=G^{-1}(\alpha)$ 充分大。采用 176 的符号，在本行内给各方向调号，使
$$
r_j=|\rho_{ij}|,\qquad \sigma_j=\sqrt{1-r_j^2},\qquad
\lambda_j=(1-r_j)/(1+r_j),\qquad Y_j(x)=r_j x+V_j.
$$
当 $\sigma_j>0$ 时 $V_j=\sigma_j U_j(W)$，其中 $U_j$ 为独立于参考投影绝对值的同一标准高斯向量 $W$ 的单位投影。各 $U_j$ 彼此允许任意相关。

局部规则使用 $r_j\ge c=a^{-4}$ 的正向检验。令 $Q(x)$ 为包含参考项的最大局部成功质量，无则为零。$X$ 为首次成功的位置，$b$ 为其中位数。$D=\mathbb E\Delta$，见 176 第 1 节。若
$$
\beta_i=\sum_{j:r_j\ge1/2}w_j\ge\alpha ,
$$
则存在绝对常数 $k>0$ 使
$$
\boxed{\quad
D\ge k a^{-25}\sum_{j:r_j\ge1/2} w_j\sigma_j e^{-\lambda_j a^2/2}.
\quad} \tag{1}
$$
参考项和任何完全重合的投影因 $\sigma_j=0$ 在右侧没有贡献。

对 $x\ge8a$，有 $r_j x\ge x/2$ 对全部 $r_j\ge1/2$ 成立。每项达不到 $x/4$ 的概率至多为 $e^{-x^2/32}$。因此以至少 $1-2e^{-x^2/32}$ 的概率，该组至少一半的质量达到 $x/4$。又 $G(2a)\le\alpha^2/2$ 对充分大的 $a$ 成立，用 $G(2a)\le e^{-2a^2}$ 和 $G(a)\ge k e^{-a^2/2}/a$ 即可。在上述事件中，达标者连同参考项构成局部成功集合，因为 $G(x/4)\le\alpha\beta_i/2$。故
$$
P(X>x)\le2e^{-x^2/32}\qquad(x\ge8a),\qquad a\le b\le8a. \tag{2}
$$

## 2　非常接近重合的项

176 式 (3) 直接给出
$$
D\ge k a^{-14}\sum_{j:r_j\ge1/2}w_j \sigma_j e^{-\lambda_j b^2/2}.
$$
对 $\lambda_j<a^{-2}$ 有 $e^{-\lambda_j b^2/2}\ge e^{-32}e^{-\lambda_j a^2/2}$。因此这部分已满足所需估计。其余项记为
$$
H=\{j:r_j\ge1/2,\ \lambda_j\ge a^{-2}\},
\qquad S=\sum_{j\in H} w_j e^{-\lambda_j a^2/2}.
$$
对这些项，$\sigma_j=(1+r_j)\sqrt{\lambda_j}\ge1/a$。下面证明 $D\ge k a^{-25}S$。两条下界取平均即得 (1)。

## 3　较早位置出现足够大的质量

只对 $H$ 中的项用 [202](202-moving-tilt.md)，沿用该篇的 $h=a^{-3},A_x,q(x)$。当 $S=0$ 时无需再证。对其中任意确定的 $x\in[a,b]$，令 $x'=x-4a^{-2}$。若 $j$ 被计入 $A_x(W)$，则
$$
U_j(W)\ge\sqrt{\lambda_j}x-4h\ge\sqrt{\lambda_j}x',
\qquad Y_j(x')\ge x',
$$
这里用 $\sigma_j\sqrt{\lambda_j}=1-r_j$。因 $x\le8a$，由 $R(x)\le x+1/x$ 在 $[x',x]$ 上积分，有 $G(x')/G(x)\le2$。当 $A_x(W)\ge2q(x)$ 时，这组连同参考项在 $x'$ 已局部成功，包括质量恰取端点的情形。因此 $X\le x'\le b-4a^{-2}$。若 $x'<a$，该事件不可能发生。

由 176 式 (2) 的 $\mathbb E|X-b|\le K D/c$ 可见，若 202 式 (1) 成立，则
$$
D\ge k c\,(4a^{-2})\,P(A_x(W)\ge 2q(x))\ge k' a^{-25} S .
$$
这里改变测度的计算全部已在 202 内完成。$X$ 和 $A_x$ 都按原标准高斯残差计算。

## 4　末点的带内质量

若 202 式 (2) 成立，记 $A=A_b(W)$，$q_b=G(b)/\alpha$。将证明
$$
\mathbb E\min(1,A/q_b)\le K a^8 D . \tag{3}
$$
先略去 $|X-b|>a^{-4}$，其概率至多 $K a^4 D/c=K a^8 D$。在剩余情形写 $p=G(X)/\alpha$，有 $p\le2q_b$。对被计入 $A$ 的任一项，
$$
X-5h\ \le\ Y_j(X)\ \le\ X-2a^{-4}.
$$
确实 $Y_j(X)-X=\sigma_j(U_j-\sqrt{\lambda_j}b)+(1-r_j)(b-X)$，再用 $\sigma_j\ge1/a$。

若其中某项已在 $Q(X)$ 对应的集合内，则 $Q(X)\ge G(X-2a^{-4})/\alpha$。由 176 式 (1) 取 $y=X$，
$$
\Delta\ge1-p/Q(X)\ge1-G(X)/G(X-2a^{-4})\ge k a^{-3},
$$
最后用 $R(u)\ge u$。此时 $\min(1,A/q_b)\le K a^3\Delta$。

若没有一项在该集合内，在 $y=X+10h$ 处，被计入 $A$ 的项均达到 $X$，因为其斜率至少 $1/2$。原有集合到 $y$ 仍然成功，加入这些新项后门槛只会降低。因此 $Q(y)\ge Q(X)+A\ge p+A$。由 $X\le 8a+a^{-4}$ 可知 $G(y)/G(X)\ge1/2$。用 176 式 (1) 得
$$
\Delta\ge \tfrac12 A/(p+A)\ge \tfrac16\min(1,A/q_b).
$$
把这两种情形和略去的概率相加即得 (3)。与 202 式 (2) 合并给出 $D\ge k a^{-19}S$，强于本节所需。证明结束。

这里把带内质量与 $G(b)/\alpha$ 相比，是能将指数里的 $b^2$ 换成 $a^2$ 的原因。若只用带内总质量的期望，在 $b$ 比 $a$ 大固定倍数时会损失指数。
