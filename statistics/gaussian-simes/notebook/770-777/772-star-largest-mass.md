# 772　中心只须同最大旧项比较，先处理远离复制的情形

2026-12-15。解析证明草稿，待独立复核。模型同 [768](../762-769/768-heavy-center.md)。固定 $0<\kappa<1/2$，令 $\max_i|r_i|\le1-\kappa$。本篇使用原始质量 $s,t_i$，随机质量加撇号。$F_i$ 是在全表只保留第 $i$ 条相关时的拒绝概率。

**命题。** 有只依赖 $\kappa$ 的 $a_0,\delta,\gamma,C>0$，使
$$
 \boxed{\quad
 \alpha\le a_0,\qquad \max_i t_i\le s^{1-\delta}
 \quad\Longrightarrow\quad
 \left|\alpha-F-\sum_i(\alpha-F_i)\right|
       \le C\alpha^\gamma\sum_i(\alpha-F_i).
 \quad} \tag{1}
$$
允许 $\sum r_i^2=1$。没有直接要求 $s$ 占总质量多少，允许 $s$ 小于 $\alpha$ 的任何固定幂。

## 1　两类随机表

先设 $\sum r_i^2<1$。固定 $K$，$k=|K|\ge2$。用 [758 第 2 节](../744-761/758-star-logarithms.md) 消去外部独立项，保留 $K$ 和中心。记所得质量为 $s',t'_i$，总和为 $b$。取 [764](../762-769/764-star-comparison.md) 和 [767](../762-769/767-sum-subsets.md) 共同允许的 $e_0>0$，令
$$
 \delta=e_0/(4(1+e_0)),\qquad x=s^{1-2\delta},\qquad M=s^{1-\delta}.
$$
有 $x^{1+e_0}\le s$。当 $b\le x$，则 $s'\ge b^{1+e_0}$。因此可用 764 式 (1) 或 767 式 (1)。按 [771](771-exceptional-tables.md) 的 $A_{K,i}$ 统一记号，有
$$
 |C_K|\le C^k\alpha^{\gamma_0(k-1)}
           \sum_{i\in K} A_{K,i}D(t'_i,s';|r_i|)
$$
其中 $\gamma_0>0$。把右端乘 $\mathbf1_{\{b\le x\}}(1-\alpha)/(1-b)$ 再积分。由 [758 第 3 节](../744-761/758-star-logarithms.md)，可把二元余量换成 $2^k(\alpha-F_i)$，因为被积量非负，去掉事件限制是上界。

## 2　较大的随机总质量

$K$ 和中心的初始总和至多 $(k+1)M$，待消去的每个标签质量至多 $M$。固定整数 $p\ge 5/\delta$，由 [770 式 (3)](770-root-moments.md)，对每个 $i\in K$，
$$
 \mathbb E[t'_i\mathbf1_{\{b>x\}}]
 \le C_p t_i ((k+2)M/x)^p
 \le C^k s^5 t_i . \tag{2}
$$
$C$ 可以依赖固定的 $p$，因 $(k+2)^p$ 可被指数控制。令 $g_i(t)=t\min(1,r_i^2\ell(t))$。$g_i(t)/t$ 不增，故 (2) 对两边把 $t'_i,t_i$ 换为 $g_i(t'_i),g_i(t_i)$ 仍成立。

使用 771 式 (2)，$s'\ge s,\ b\le\alpha$，且消去公式的系数不超过 1。于是 $b>x$ 部分对 $|C_K^{\rm full}|$ 的贡献至多为
$$
 C^k s^3\alpha^{(k-2)/2}\sum_{i\in K} A_{K,i}g_i(t_i)
 \le C'^k s^2\alpha^{(k-2)/2}\sum_{i\in K} A_{K,i}(\alpha-F_i).
$$
最后用 771 式 (4)。由于 $s\le\alpha$，额外的幂至少有 $\alpha^{(k-1)/2}$ 这么强的衰减。

## 3　求和与极限

令 $\gamma=\min(\gamma_0,1/2)$。用 771 式 (1) 对固定 $k,i$ 求和，再对 $k\ge2$ 求几何级数，得到 (1)。按 [768 第 2 节](../762-769/768-heavy-center.md) 同时收缩相关后取极限，结论保留到 $\sum r_i^2=1$。取 $a_0$ 足够小，任意非零相关都给出 $F<\alpha$，由 771 式 (4) 或二元严格性。
