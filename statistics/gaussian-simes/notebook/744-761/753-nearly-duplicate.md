# 753　近乎复制时，直接控制两类相反的过线

2026-12-15。解析证明草稿，待独立复核。使用 [749](749-single-pair.md) 的星形表，但这一步可任选一个旧项 $j$，相关取正，$r=r_j<1$。令
$$
 t=t_j,\quad b=t+s,\quad q=\min(t,s)/b,\quad
 \sigma=\sqrt{1-r^2},\quad D=\sigma z_b .
$$
存在绝对常数 $a_0,c_0,c_1>0$，使
$$
 \boxed{\quad \alpha\le a_0,\quad 0<D\le c_0 q
    \quad\Longrightarrow\quad \alpha-F\ge c_1 bD .\quad} \tag{1}
$$
这里 $t/s$ 可任意趋零或无穷，其他项的数量和权重没有限制。若 $r=1$，则合并后独立，恰好等号。

## 1　精确差值

写 $Y=rX+\sigma Z$，其中 $X=X_j$，$Z$ 为其余旧项和独立噪声的标准正态线性组合。仍记 $p=G(|X|),p_*=G(|Y|)$，用其余旧项定义 $A',U=Q'_t,V=Q'_s,W=Q'_b$。由 749 式 (3) 和 $\mathbb E[\mathbf1_{A'}(W-U)]=s$，
$$
 F-\alpha=P_+-P_-,\qquad
 \begin{aligned}
 P_+&=\Pr(A',p>W,p_*\le V),\\
 P_-&=\Pr(A',U<p\le W,p_*>W).
 \end{aligned} \tag{2}
$$
下证沿任意 $\alpha\to0,\ D/q\to0$ 的序列，$P_+=o(bD)$ 而 $P_-\ge c bD$，常数绝对。这足以推出 (1)，若不存在共同门槛，可令两参数同时小于 $1/k$ 取违反固定小余量的表。

## 2　从未合并入选变为单项入选

$P_+$ 要求 $|X|< z_W$ 且 $|Y|\ge z_V$。从而
$$
 z_W-\sigma |Z|\le |X|<z_W,\qquad
 \sigma |Z|\ge z_V-z_W\ge t/g(z_W)
$$
因为 $W-V\ge t$。有 $g(z_W)\le C W z_b$。给定其余变量，$X$ 仍独立标准正态，半正态密度在上面区间至多为 $g(z_W)e^{D|Z|}$。因此
$$
 P_+\le C bD\int |Z|e^{D |Z|}
  \mathbf1_{\{(W/b)|Z|\ge c\, t/(bD)\}}\,d\nu_b,
 \qquad d\nu_b=\mathbf1_{A'}(W/b)\,d\Pr .
$$
在 $\nu_b$ 下 $W/b\to1$ 依概率成立。因为在 $A'$ 上 $W/b\ge1$，且 $\mathbb E[\mathbf1_{A'}(W/b-1)]=T-t$，再用 [752](752-weighted-exponential.md) 的总变差界即可。$Z$ 在此测度下有一致指数矩，$t/(bD)\to\infty$，故指示事件概率趋零，积分为 $o(1)$。

## 3　从合并入选变为失败

事件
$$
 A',\qquad W\le2b,\qquad 1\le |Z|\le2
$$
在原测度下有绝对正的概率下界。因为 $\Pr((A')^c)=T-t$ 且 $\Pr(A',W>2b)\le T-t$。此时 $z_W\ge z_{2b}\ge z_b/2$，并有
$$
 z_U-z_W\ge s/g(z_W)\ge c s/(b z_b)\gg\sigma .
$$
取 $X$ 与 $Z$ 异号且 $z_W<|X|<z_W+\sigma/2$。此时 $U<p\le W$，且对充分大的序号，$Y$ 与 $X$ 同号、$|Y|<z_W$。给定其余变量后这一选择的概率至少为 $c\sigma g(z_W)\ge c' bD$。这里密度在该小段内的比值由 $D\to0$ 控制。故 $P_-\ge c'' bD$，完成证明。

本篇把 [66 第 1 节](../051-100/66-star-anchor.md) 需要的可比质量假设替换为 752 的加权指数矩。代价是这里要总水平充分小。
