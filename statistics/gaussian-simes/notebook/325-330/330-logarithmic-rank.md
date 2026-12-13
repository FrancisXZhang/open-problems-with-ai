# 330　秩至多为 $152\log m$ 的一族奇异相关矩阵

2026-12-13。局部证明草稿，待独立复核。先给只涉及原矩阵的条件，再说明确实有矩阵满足它们，且 [324](../319-324/324-both-limits.md) 对标准化残差的充分条件在这里不可能满足。

## 1　原矩阵条件

取等权，令 $L=\log\log m,\ \delta=120\log L/L$。若半正定相关矩阵 $R$ 满足
$$
 \max_{i\ne j}|\rho_{ij}|\le1-3\delta,\qquad
 \frac{\|R\|_{\rm op}}{m}\le(\log m)^{-3/10},\qquad
 \min_i\frac{\#\{j:|\rho_{ij}|\ge0.9\}}m\ge(\log m)^{-1/2},
 \tag{1}
$$
则对充分大的 $m$，
$$
 \boxed{\quad F(\alpha)<\alpha
 \qquad(0<\alpha\le1-2/\log\log m).\quad} \tag{2}
$$
这里 $F$ 是原题的双侧拒绝概率，起始维数未知。取 [328](328-neighbor-profile.md) 乙类的 $n=m,\ r=0.9,\ s=0.3,\ p=0.5,\ q=0.6,\ u=1,\ A=120$。有
$$
 120>32(1+2u)/(3s),\qquad
 0.5+(1-0.9^2)0.6=0.614<0.81,\qquad
 0.6>0.5(1+0.9)/(2\cdot0.9).
$$
所以 (2) 成立。若只关心固定的 5%，用 328 式 (4) 就已足够。

## 2　有重叠邻域的低秩构造

取 $g=\lfloor(\log m)^{4/5}\rfloor$，取 $k$ 为不超过 $(\log m)^{2/5}$ 的最大偶数。以下 $m$ 充分大，故 $4k<g$。在模 $g$ 的循环坐标中，用标准基向量 $e_j$ 构造
$$
 a_j=\frac1{\sqrt{2k}}\left(\sum_{l=0}^{k-1}e_{j+l}-\sum_{l=k}^{2k-1}e_{j+l}\right).
$$
将 $m$ 个指标尽可能均匀地分配到 $g$ 个起点，各起点的个数差至多 1。令 $T$ 为相应 $a_j$ 的 Gram 矩阵。若起点的循环距离为 $l$，内积为
$$
 C(l)=
 \begin{cases}
 1-3l/(2k),&0\le l\le k,\\
 -(2k-l)/(2k),&k\le l\le 2k,\\
 0,&2k\le l\le g/2 .
 \end{cases}
$$
第一段有两块同号重叠，各长 $k-l$，一块异号重叠长 $l$。第二段只剩异号重叠。

另取一个秩至多 $d=\lceil150\log m\rceil$ 的相关矩阵 $S$，要求
$$
 \max_{i\ne j}|S_{ij}|\le1/5,\qquad \|S\|_{\rm op}/m\le2/d .
$$
第 3 节证明存在。令
$$
 R=(1-5\delta)T+5\delta S .
$$
对充分大的 $m$，这给出一族秩至多 $g+d\le152\log m$ 的半正定相关矩阵。非对角绝对值至多为 $1-4\delta$。对任意固定起点，至多 $4k+1$ 个起点与之内积非零。故
$$
 \|T\|_{\rm op}/m\le(4k+1)\lceil m/g\rceil/m=O((\log m)^{-2/5}).
$$
这给出 (1) 中的算子范数条件。

距离不超过 $\lfloor k/40\rfloor$ 的起点内积至少 $77/80$。相应的原始相关至少为 $(1-5\delta)77/80-\delta$，最终超过 0.9。其指标比例至少
$$
 (2\lfloor k/40\rfloor+1)\lfloor m/g\rfloor/m
 =(1/20+o(1))(\log m)^{-2/5}\ge(\log m)^{-1/2}.
$$
这些邻域有大量重叠。同一起点的两个不同指标的相关至少为 $1-6\delta$，趋近 1。起点 $0,k/2,k$ 间的三个内积为 $1/4,1/4,-1/2$，原始相关的符号最终仍为两正一负。即使逐个变号也不能使全部相关非负。

## 3　剩余矩阵的存在性

取 $m$ 个相互独立、各坐标独立等概率为 $\pm1/\sqrt d$ 的单位向量 $s_i$，$S$ 为它们的 Gram 矩阵。独立公平符号的矩母函数 $\cosh t\le e^{t^2/2}$，对每对的内积给出
$$
 \Pr\{|S_{ij}|>1/5\}\le2e^{-d/50}.
$$
并集上界至多为 $m^2e^{-d/50}\le1/m$。令 $U=m^{-1}\sum_i s_i s_i^\top$，则 $\mathbb E U=I/d$，由独立性和 $\|s_i s_i^\top\|_F=1$，
$$
 \mathbb E\|U-I/d\|_F^2=(1-1/d)/m .
$$
所以 $\|U-I/d\|_F>1/d$ 的概率至多为 $d^2/m$。余下情形 $\|S\|_{\rm op}/m=\|U\|_{\rm op}\le2/d$。两种失败概率之和最终小于 1，足以证明存在，无需抽样。

## 4　为什么旧的残差条件在此不可能成立

设任意秩至多为 $152\log m$ 的相关矩阵满足 (1)，考虑把它写为 [324 第 2 节](../319-324/324-both-limits.md) 的任意分解
$$
 R=VV^\top+B S' B,\qquad
 B_{ii}=\sqrt{1-\|v_i\|^2}>0 ,
$$
其中 $V$ 的第 $i$ 行是 $v_i^\top$，$B$ 为对角阵，$S'$ 是残差相关矩阵。由半正定性，$\ker R\subseteq\ker(B S' B)$。因此 $\operatorname{rank} S'\le\operatorname{rank} R$。由迹，
$$
 \|S'\|_{\rm op}/m\ge1/(152\log m).
$$
另一方面，对每个 $i$，
$$
 \frac1m\#\{j:|\langle v_i,v_j\rangle|\ge1/2\}
 \le\frac4m\sum_j\langle v_i,v_j\rangle^2
 \le4\|R\|_{\rm op}/m\le4(\log m)^{-3/10}.
$$
要满足 324 式 (2)，至少一行的左端须达到 $w$，故 $w\le4(\log m)^{-3/10}$。再由该式，必须有
$$
 \|S'\|_{\rm op}/m\le(\alpha w/5)^{132}\le(\log m)^{-39.6}.
$$
这与秩下界矛盾。因此没有任何这样的重新分解能满足 324 式 (2)。这里比较的是本项目的两组充分条件，不主张排除其他证明方法。

[常数与循环向量核验](../checks/certify_horizon.py)及[结果](../results/horizon-checks.txt)检查本组草稿中的标量界和有限样例。[局部代数核验](../horizon.smt2)及[记录](../results/horizon-algebra.txt)检查若干代数蕴含。这些计算均不能取代对条件高斯积分及其前置引理的审查。
