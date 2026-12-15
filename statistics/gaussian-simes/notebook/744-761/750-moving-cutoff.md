# 750　允许门槛在正态坐标中向内移动

2026-12-15。解析证明草稿，待独立复核。沿用 [749](749-single-pair.md) 的模型和符号。下面只估计原表接受时的概率。$\alpha=T+s\le G(4)$，令 $\eta_0=(1-1/\sqrt2)^2/128$。

**命题。** 对 $0\le\lambda\le1$，有绝对常数 $C$ 使
$$
 \boxed{\quad\Pr\{A,\ |Y|\ge z_{Q_s}-\lambda/z_{Q_s}\}
       \le s(1+C\alpha^{\eta_0}+C\sqrt\lambda).\quad} \tag{1}
$$
允许相关平方和为 1，且没有旧项时可直接用正态尾比。$\lambda=0$ 是 749 的结论。这里的平移针对强制成功集的随机门槛，不能直接从边际均匀性得出。

## 1　不含最大系数的部分

设有旧项，选出最大系数 $r=r_j$。与 749 式 (3) 一样分成两部分。$p>W$ 时使用 $V=Q'_s$，且 $W\ge b=t+s$。此部分至多为
$$
 \Pr(p>b,p_*\le s)+C s(\alpha^{\eta_0}+\lambda). \tag{2}
$$
事实上，若 $V\le(1+\sqrt\alpha)s$，由风险率上界
$$
 G(z-\lambda/z)\le G(z)\exp(2\lambda)\le (1+C\lambda)G(z)
 \qquad(z\ge4)
$$
和 $p_*$ 均匀得到所需误差。其余部分按 [748 第 1 节](748-small-level-insertion.md) 对删去 $j$ 的旧表处理。只需核对 [747 式 (4)](747-conditional-tail.md) 在 $\kappa=1-1/\sqrt2$、门槛减去 $1/z$ 后仍成立。内部 $v\le w^{2\eta_0}$ 时用同篇第 2 节的 $z-2/z$ 估计。其余情形用 $1/z\le\kappa z/4$，当最大内部单项的贡献至多 $(1-3\kappa/4)z$ 时，剩下的两个绝对值至少有一个达到 $\kappa z/4$，原证明适用。

## 2　含最大系数的部分

只需处理 $0<\lambda\le1$。按照 749 第 3 节保留 $W\le(1+\sqrt{\alpha})b$ 且 $W-s<p\le W$ 的部分，误差至多 $2s\sqrt\alpha$。这里 $z_W$ 可能远小于 $z_s$，因此按 $\sigma z_b$ 的大小分支。

若 $\sigma z_b\ge\sqrt\lambda$，则 $z_W\ge z_b/2$。正向的标准化门槛比 749 式 (4) 至多再降
$$
 \lambda/(\sigma z_W)\le 2\sqrt\lambda .
$$
负向概率至多 $G(z_\alpha-1/z_\alpha)/2\le C\alpha$，因 $\sigma\le1$。与 (2) 相加，用 749 式 (2) 即证。

若 $\sigma z_b<\sqrt\lambda$，则 (2) 中的主项很小。由高斯回归，$\Pr(p>b\mid p_*=u)$ 关于 $u$ 不减，因此
$$
 \Pr(p>b\mid p_*\le s)\le \Pr(p>b\mid p_*\le b) .
$$
$p>b,\ p_*\le b$ 蕴含 $z_b-\sigma |Z|\le |X|<z_b$。因 $X$ 与 $Z$ 独立，积分半正态密度，得到该联合概率至多
$$
 g(z_b)\sigma\,\mathbb E[|Z|e^{z_b\sigma |Z|}]\le C b\sqrt\lambda.
$$
于是 (2) 中的主项至多 $C s\sqrt\lambda$。含 $j$ 的部分直接用 $\mathbb E[\mathbf1_{A'}(W-U)]=s$ 控制，合并仍得 (1)。这种处理也允许 $\sigma=0$。
