# 996　按相关图的连通集展开份额，截断只访问有限个邻居

2026-12-15。解析证明草稿，待独立复核。为把 [994](../991-995/994-large-systems.md) 从独立小组推广到整张相关图可能连通的系统，本篇给出一个有限恒等式。它不要求统计独立。

## 1　图与份额

一共 $m$ 项，每项质量 $t=\alpha/m$，$0<\alpha<1$。按 [983](../983-990/983-exterior-window.md) 定义最大成功集及份额。将各项分成若干非空的单元，单元集合为 $\mathcal V$，赋予任意简单无向图。对 $A\subseteq\mathcal V$，只保留 $A$ 的全部标签，各自质量仍为 $t$。记其中单元 $i$ 得到的总份额为 $f_i(A)$，若 $i\notin A$ 则为零。全系统的拒绝指示为 $\sum_i f_i(\mathcal V)$。

对非空 $S\subseteq\mathcal V$，写 $N[S]$ 为含自身的闭邻域，$I_S=\mathcal V\setminus N[S]$。对 $J\subseteq\mathcal V\setminus S$ 写
$$
             D_{S,J} f_i=\sum_{A\subseteq S}(-1)^{|S|-|A|} f_i(A\cup J).
$$
定义 $L_S=\sum_{i\in S}D_{S,I_S}f_i$。这恰是把 $I_S$ 作为外部时，$S$ 内全部份额的集合差分，删去的是整个单元。

## 2　有根展开

给定整数 $\ell\ge3$。则逐点有
$$
       \sum_{i\in\mathcal V}f_i(\mathcal V)
          =\sum_{\substack{S\text{ 连通}\\1\le |S|<\ell}} L_S
             +\mathcal R_\ell . \tag{1}
$$
$\mathcal R_\ell$ 是若干 $D_{S,J} f_i$ 之和，其中 $S$ 连通，$|S|=\ell,\ i\in S$，$J$ 与 $S$ 不交。若图的最大度至多 $H$，每个根 $i$ 产生的余项个数至多 $2^{H\ell}$，每个单元所在的大小小于 $\ell$ 的连通集个数也至多 $2^{H\ell}$。

证明。固定根 $i$，从 $S=\{i\}, J=\mathcal V\setminus\{i\}$ 开始，此时 $D_{S,J}f_i=f_i(\mathcal V)$。当 $|S|=\ell$ 时立即保留为余项。否则若 $J$ 中有 $S$ 的邻居，按固定次序选第一个 $j$，用
$$
       D_{S,J}f_i=D_{S,J\setminus\{j\}}f_i
                         +D_{S\cup\{j\},J\setminus\{j\}}f_i \tag{2}
$$
分支。这由差分定义直接得到。第一支排除 $j$，第二支把 $j$ 纳入差分。若已无邻居，则 $J=I_S$，因为排除的每个单元都邻接最终的 $S$。对含根、大小小于 $\ell$ 的任一连通集，按所访问的 $j$ 是否属于该集选择分支即可唯一到达它。每条路径只访问最终 $S$ 的邻居，每个访问一次，故最多 $H\ell$ 次。将所有根的展开相加得到 (1)。

## 3　支集

若 $i\in S$ 且 $D_{S,J} f_i\ne0$，则每个 $S$ 中的单元都至少有一个标签，能在某个子系统中入选。否则相应单元加入或删去完全不改变任何入选集合，差分中两两抵消。子系统的成功集在完整系统中仍成功。因此每个这样的标签也在完整系统中入选。

对 $L_S$ 可进一步限定到子系统 $S\cup I_S$。若 $S$ 共含 $k$ 个原始标签，令 $q=Q_{I_S}(kt)$ 为把 $S$ 全部强制选入的最大总质量，$Q$ 采用 [991](../991-995/991-uniform-exterior.md) 的定义，下标表示相应单元中的所有标签。则
$$
       L_S\ne0\quad\Longrightarrow\quad
       \text{每个 }j\in S\text{ 都至少有一项满足 }p\le q . \tag{3}
$$
此外，$D_{S,J} f_i$ 的绝对值至多 $2^{|S|}$，$L_S$ 的绝对值也至多 $2^{|S|}$，后者因为每个子系统中 $S$ 的份额之和至多为 1。
