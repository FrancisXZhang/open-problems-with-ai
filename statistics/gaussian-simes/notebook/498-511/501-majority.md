# 501　只选中一组的小部分权重时的估计

2026-12-14。解析证明草稿，待独立复核。使用 [500](500-cluster-question.md) 的记号，固定 $\alpha\ge\alpha_*>0$，令
$$
 \tau=\alpha_*\lambda/10000,\qquad
 K=z_{\alpha_*\lambda/2}+3,\qquad
 T=\sum_i w_i s_i,\qquad
 L=\sum_i w_i\mathbf1_{\{|V_i|>\tau\}} .
$$
所有 $s_i\le 3\Delta$，$\Delta\to0$。记 $L$ 为异常质量。下面估计也可在固定至多两个正交高斯坐标后，对其余标准高斯变量使用。

## 1　同时适用于整个有界区间

设 $P$ 为秩至多 2 的正交投影，写 $Y=y+U$，其中 $y=PY$ 的允许范围是 $\|y\|\le H$，$H$ 为固定常数，$U=(I-P)Y$。存在仅依赖 $U$ 的 $L^*$，同时控制整个范围的 $L$，且对任意固定 $k\ge1$ 有
$$
 \mathbb E L^*\le C_{H,k}\sum_i w_i s_i^k .
$$
事实上可在各指示中用 $|\langle v_i,U\rangle|+Hs_i$ 替换 $|V_i|$，再用绝对矩界。特别地 $\mathbb E L^*=o(T)$。若 $T=0$，所有这些误差都取零。下文去掉 $L^*\ge\lambda/10$ 的情形，概率为 $o(T)$。取 $P=0$ 可得到无条件版本。

对任意向量 $e_i$ 和正系数 $d_i$，同理有
$$
 \mathbb E\sum_i d_i(|\langle e_i,U\rangle|+H\|e_i\|)
 \le(1+H)\sum_i d_i\|e_i\| .\tag{1}
$$
这使得用随机误差估计一个边界带的宽度时，可以先固定其余高斯坐标，再对带内的一个或两个坐标积分。

## 2　有过半数入选的组

在 $|X_j|\le K$ 对所有 $j$ 成立的区域内研究成功。取按包含关系最大的成功集 $I$。它存在且唯一，因为两个成功集的并仍成功。置 $q=w(I)$，$t=z_{\alpha q}$，$S$ 为 $I$ 占本组权重至少一半的组集。

若某组在 $I$ 中所占比例小于一半，入选成员必全有 $|V_i|>\tau$。否则其中一个非异常成员与该组每个非异常成员的双侧 p 值相差至多
$$
 2\tau+2K(3\Delta)^2 <3\tau .
$$
这里用 $G(|x|)$ 的 1-Lipschitz 性和 $1-c_i\le s_i^2$。加入该组所有非异常成员增加的质量至少为 $\lambda/2-L> 3\tau/\alpha_*$，新集仍成功，与最大性矛盾。故
$$
 q\le W(S)+L,\qquad
 q\le W(S)-W_j m_j+L\quad (j\in S),\qquad
 m_j=1-\sum_{i\in I\cap C_j}\pi_i . \tag{2}
$$
只要 $S$ 非空就有 $t\le K-3$。若另有 $|X_j|\le a+\tau/4$ 且 $t\ge a+\tau$，则 $j\notin S$，因为该组只有异常成员可能成功。

## 3　所有组都不到一半

在前述有界区域，若 $S$ 为空，则 $G(t)\le L$。对固定 $t_0>2(K+1)$，当 $t\le t_0$ 时只需排除 $L^*\ge G(t_0)$，概率为 $o(T)$。当 $t>t_0$ 时，任一入选成员满足 $|V_i|\ge t-K$。取 $t_0$ 充分大的整数，对于某个整数 $l\ge t_0$ 必有
$$
 \sum_i w_i\mathbf1_{\{|\langle v_i,U\rangle|+Hs_i\ge l-K\}}
 \ge G(l+1).
$$
其并集概率至多
$$
 \sum_{i:s_i>0} w_i\sum_{l\ge t_0}
 \frac{2\exp(-l^2/(8s_i^2))}{G(l+1)}
 \le C\sum_i w_i s_i^2=o(T).
$$
先令 $Hs_i\le1$，再用 $G(l+1)\ge2\phi(l+2)$。对足够小的 $s_i$，级数被常数乘 $\sum_{l\ge t_0}\exp(-l^2/(16s_i^2))$ 控制，后者为 $O(s_i^2)$。故整个第 3 节只需删除 $U$ 中概率为 $o(T)$ 的集合。即使某一项权重远小于任何给定的 $\Delta$ 的幂，估计仍然适用。
