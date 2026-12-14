# 595　同时固定多项时如何处理并列最优

2026-12-14。解析证明草稿，待独立复核。补写 [594](../592-594/594-six-lines-outline.md) 提纲的第 1 至 3 步。沿用 [592](../592-594/592-simultaneous-centres.md) 的记号。所有直线互异，均用单位向量表示，张成 $\mathbb R^d$。权重严格为正，总和不超过 1。假设每个 $J_i=0$。

## 1　性质与一般点

令 $E$ 为由原表中若干方向生成的非零真子空间，记 $W=E^\perp$。考虑如下性质 $\mathcal C(E)$。

> 对每个非零 $y\in W$，至少存在 $f(y)$ 的一个最优集合，其中至少一个达到最小绝对投影的方向属于 $W$。

这里
$$
 f(y)=\max_{\varnothing\ne S\subsetneq\{1,\ldots,g\}}
       \frac{\min_{l\in S}|u_l^\top y|}{z_{w(S)}},
 \qquad z_q=(2\bar\Phi)^{-1}(q).
$$
对一维的 $E$，由 [583 第 2 节](../583-591/583-projection-equality.md) 已有 $\mathcal C(E)$。若 $\mathcal C(E)$ 成立，则原表中属于 $W$ 的所有方向张成 $W$。否则在 $W$ 内取垂直于这些方向的非零 $y$，得到 $f(y)=0$，与原表张成全空间矛盾。

对固定 $E$，在 $W$ 中满足上述存在性结论的点集加上原点是闭的。对每个集合与其中的每个候选成员，只须检查有限个非严格比较，再取有限并即可。若 $\mathcal C(E)$ 失败，可以取一个失败的非零点 $y$，同时避开下述有限个真超平面。对每个非空真子集 $S$、每个 $l\in S$ 和每个符号 $\sigma=\pm1$，列出
$$
 b_{S,l,\sigma}=\frac{\operatorname{proj}_W(\sigma u_l)}{z_{w(S)}} .
$$
任意两个不同的向量 $b,b'$ 都要求 $(b-b')^\top y\ne0$。因此，分母不同的两个分支若在该点并列，则它们调号后达到最小值的方向在 $W$ 上的投影除以各自的分母必定相等。即使 $\dim W=1$ 也可这样选择。

## 2　并列集合在同一尺度上的比较

记 $B=f(y)>0$，最优集合族为 $\mathcal A$。对 $S\in\mathcal A$，记
$$
 c_S=Bz_{w(S)},\qquad M_S=\{l\in S:|u_l^\top y|=c_S\}.
$$
调号使所有非零投影为正。由一般点选择，存在同一个 $a\in W$，使
$$
 \operatorname{proj}_W u_l=c_S a,\qquad a^\top y=1
 \quad(S\in\mathcal A,\ l\in M_S).
$$
事实上可把共同的 $b_{S,l,+}$ 除以 $B$ 得到 $a$。于是对于 $l\in M_S$，
$$
 \|\operatorname{proj}_E u_l\|=r_S=\sqrt{1-c_S^2\|a\|^2}>0,\qquad
 \lambda_S=\frac{r_S}{c_S}=\sqrt{c_S^{-2}-\|a\|^2}. \tag{1}
$$
严格正来自该点的存在性结论失败。选一个使 $c_S$ 最大的集合 $S_*$，则 $\lambda_*=\lambda_{S_*}=\min_{S\in\mathcal A}\lambda_S>0$。下文始终使用这个 $S_*$，不随扰动方向改变。

对 $E$ 中任一单位向量 $n$，令
$$
 D(n)=\lim_{t\downarrow0}\frac{f(y+t n)-B}{t B}.
$$
有限多个严格落后的集合在充分小的扰动下仍落后。每个最优集合中原本高于该集合最小值的成员也仍高于最小值，达到者的符号固定。因此对这个单侧导数有精确表示
$$
 D(n)=\max_{S\in\mathcal A}\ \min_{l\in M_S}\frac{u_l^\top n}{c_S}
 \quad\Longrightarrow\quad -\lambda_*\le D(n)\le0 . \tag{2}
$$
下界用 $S_*$ 和柯西不等式。上界用 [592 式 (2)](../592-594/592-simultaneous-centres.md) 的局部极大性。

## 3　一个余维一子空间强制两条直线出现

设 $D\subset E$ 是由原方向生成的非零子空间，在 $E$ 中余维为一，满足 $\mathcal C(D)$。取 $n$ 为 $E$ 中垂直于 $D$ 的单位向量。因 $y+t n\in D^\perp$，对于充分小的 $t>0$，有某个取到 $f(y+t n)$ 的集合 $T$ 和其中的最小值实现者 $l$，使 $u_l\in D^\perp$。第 2 节的有限性说明 $T\in\mathcal A$ 且 $l\in M_T$。各分支在沿此射线的一个充分短的右区间内都按固定斜率比较，故
$$
 D(n)=\frac{u_l^\top n}{c_T}=\pm\lambda_T .
$$
最后一步用 $D^\perp=W\oplus\mathbb R n$。式 (2) 和 $\lambda_T\ge\lambda_*>0$ 迫使 $D(n)=-\lambda_*$。

在 (2) 的最大值中单看 $S_*$，其内层最小值既不小于 $-\lambda_*$，又不大于已知的最大值 $-\lambda_*$。故它达到 $-\lambda_*$，柯西不等式取等号。有一项 $h\in M_{S_*}$ 满足 $\operatorname{proj}_E u_h=-r_{S_*} n$。对 $-n$ 重复同一论证。写 $p=c_{S_*}a$、$r=r_{S_*}$，得到
$$
 \boxed{\quad p+r n,\quad p-r n\quad} \tag{3}
$$
同时为原表中的单位方向，且都在 $M_{S_*}$ 中。这里 $0<r<1$，因为 $p^\top y=c_{S_*}>0$。**对每个符合条件的 $D$，式 (3) 用的 $p,r$ 都相同。** 这一步避免了把不同扰动下临时选出的最优集合误认成同一集合。

[下一篇](596-six-lines.md)用此结论检查第 594 篇的归纳步骤。
