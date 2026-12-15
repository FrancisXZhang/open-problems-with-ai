# 748　有限新增质量下，分离单项过线和联合过线

2026-12-15。解析证明草稿，待独立复核。独立标准正态 $X_i$ 的旧表质量为 $t_i>0$，总和为 $T$，接受事件为 $A$。新增项为
$$
 Y=\sum_i r_i X_i+\tau N,\qquad \sum_i r_i^2+\tau^2=1,
 \qquad p_*=G(|Y|),
$$
其中 $N$ 为独立标准正态。其质量为 $s>0$，记 $\alpha=T+s<1$，拒绝概率为 $F$。允许 $\tau=0$ 和任意质量比。绝对值检验下可各自变号使 $r_i\ge0$。记号见 [746](746-forced-membership.md)、[747](747-conditional-tail.md)。

## 1　排除几乎重合后，额外的联合过线概率比新增质量小一阶

固定 $0<\kappa<1$。若 $\max_i r_i\le1-\kappa$，$\alpha\le G(4)$，则 $\eta=\kappa^2/128$ 满足
$$
 \boxed{\quad 0\le F-T-\Pr(A,p_*\le s)
       =\Pr(A,s<p_*\le Q_s)\le C_\kappa s\alpha^\eta .\quad} \tag{1}
$$
这里 $C_\kappa$ 仅依赖 $\kappa$。没有先令 $s\to0$ 而固定旧表的要求。

取 $\epsilon=\sqrt{\alpha}$。在 $Q_s\le(1+\epsilon)s$ 部分，用 $p_*$ 边际均匀得到上界 $\epsilon s$。对其余部分给定 $A,S_s$，用 747 式 (4)。其中 $w=Q_s$ 项积分后至多为
$$
 (1+\epsilon^{-1})\mathbb E[\mathbf1_A(Q_s-s)]
 =(1+\epsilon^{-1})s T .
$$
$w^\eta v$ 项至多为 $s\alpha^\eta$，$D_2$ 项至多为 $s\alpha$，均由 746 式 (5) 得到。合并即证。

所以在此范围内
$$
 \alpha-F=\Pr(A^c,p_*\le s)-E,\qquad 0\le E\le C_\kappa s\alpha^\eta . \tag{2}
$$
右边的主项可以直接读取为新增项单独过线时，原表已有拒绝的概率贡献。

## 2　严格符号和一个极限

若有一个 $j$ 满足
$$
 \bar\Phi\left(\frac{z_{t_j}-r_j z_s}{\sqrt{1-r_j^2}}\right)>C_\kappa\alpha^\eta ,
$$
则 $F<\alpha$。事实上给定 $|Y|\ge z_s$，只取 $X_j$ 与 $Y$ 同号的一边，高斯回归给出 $\Pr(p_j\le t_j\mid p_*\le s)$ 的上述左侧下界。旧表单项成功足以使 $A^c$ 发生。特别地，在 $\alpha\to0$ 的任意序列上，只要 $z_{t_j}-r_j z_s$ 有固定上界，最终严格成立。若此差趋于负无穷，则还有 $(F-T)/s\to0$。

例如，固定 $0<c\le1-\kappa$ 和 $0<\gamma<c^2$，允许 $n$ 随意变化。若某个 $r_j\ge c$ 且 $t_j\ge s^\gamma$，则 $z_{t_j}\le z_{s^\gamma}=(\sqrt\gamma+o(1))z_s$，符合后一个结论。分位数渐近由 747 中的 Mills 界直接得到。

## 3　最多留下一个特殊标签

取系数最大的标签 $j$，其余每个 $r_i\le1/\sqrt2$。删去 $j$ 得旧表 $A'$ 和门槛 $Q'_s$。把 $r_j X_j+\tau N$ 当作独立于余下旧项的高斯噪声，方差为零时直接删除。因此无论 $r_j$ 多接近 1，总有
$$
 \Pr(A',s<p_*\le Q'_s)\le C s\alpha^{\eta_0},
 \qquad \eta_0=(1-1/\sqrt2)^2/128 . \tag{3}
$$
当旧表其余部分为空时左侧为零。下一篇只需额外处理包含 $j$ 的新增成功集。
