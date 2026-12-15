# 1127　把一组非常接近的变量换成一个带负向偏移的门槛

2026-12-15。解析证明草稿，待独立复核。下面处理 $a\to\infty$。困难在于另一组的权重可能小到令两组单独使用时的门槛相差任意多。本篇给出一个只用大组的引理。

## 1　设定与结论

组内已调号，标准高斯边际 $Z_i$ 的最小相关趋于 1，归一化权重 $\pi_i>0$ 合计为 1，$s_{ij}=\sqrt{1-\rho_{ij}^2}$。取 [1098 第 1 节](../1098-1107/1098-group-radius.md) 的代表 $X$ 及半径 $u$。即
$$
 u=\min_i\inf\{r\ge0:\ \sum_{j:s_{ij}>r}\pi_j\le r\}.
$$
令 $s_i$ 为各成员到代表的相应距离。核心 $C=\{i:s_i\le u\}$ 的权重至少为 $1-u$，$\sum_i\pi_i s_i\le2u$，对每个 $i$ 有 $\sum_{j:s_{ij}\ge u}\pi_j\ge u$。按 $X$ 的符号同时翻转，写
$$
   x=|X|,\qquad Z_i=\rho_i x+H_i,\qquad
   \rho_i=\operatorname{Corr}(Z_i,X)\ \text{（翻转前）}.
$$
$H$ 是与 $x$ 独立的中心高斯向量，$\operatorname{sd}H_i=s_i$。设 $u$ 比 $a$ 的任何负幂都小，即对所有固定 $m>0$ 有 $a^m u\to0$，允许 $u=0$。令
$$
 \xi=1/(8a),\quad
 B_0(H)=\max_{I:\pi(I)\ge1/2}
          \left(\min_{i\in I}H_i-\xi(1-\pi(I))\right),\quad
 R=\sum_i\pi_i |H_i|,\qquad
 B=\max(-au,B_0(H))+\xi R/a .                                     \tag{1}
$$
本篇证明存在绝对常数 $c_0>0$，对充分靠后的项
$$
       B\ge-au,\qquad |B|\le au+5R,\qquad \mathbb E B\le-c_0u/a.
                                                                    \tag{2}
$$
若 $c=a+o(1/a)$，还有
$$
       \Pr(x+B\ge c)\le G(c)(1-c_1 u)                              \tag{3}
$$
对某个绝对常数 $c_1>0$ 成立。本文 $G=2\bar\Phi,\ g=2\phi$。若 $u=0$，$B=0$，各式直接成立。以下先设 $u>0$。

## 2　将两个相反的残差配对

令 $I,I'$ 分别在 $H,-H$ 时取得 (1) 的最大值，$l=1-\pi(I),\ l'=1-\pi(I')$。若二者有非空交集 $J$，则
$$
    -B_0(H)-B_0(-H)\ge \xi(l+l')+\max_{j\in J}H_j-\min_{j\in J}H_j .
                                                                    \tag{4}
$$
这只用 $\min_I H_i\le\min_J H_i$ 及 $-\min_{I'}(-H_i)\ge\max_J H_i$。

为保证交集，先取
$$
        Q=4\sum_{i\in C}\pi_i|H_i|,\qquad Q\le au/2 .
$$
对任意候选集合，与核心的交集权重至少为 $1/2-u\ge1/4$，故其最小残差至多 $Q$，这对两种符号都成立。若任一个 $B_0$ 低于 $-au$，则把两个 $B_0$ 分别截在 $-au$ 以上后，二者和的相反数至少为 $au/2$。否则两集合都有 $l,l'\le(au+Q)/\xi=o(1)$，故 (4) 适用。

还需证明在后一个分支中，交集不能总挤在很小的残差区间。记 $m_i=\sum_{j:s_{ij}\ge u}\pi_j\ge u$，取统计量
$$
 N=\sum_i\pi_i\sum_{j:s_{ij}\ge u}
        \frac{\pi_j}{m_i}\mathbf1_{\{|H_i-H_j|\ge u/2\}} .
$$
有 $0\le N\le1$ 且 $\mathbb E N\ge1/3$。事实上用原变量的单位向量表示 $z_i,z_j,x_0$，则
$$
 |\rho_i-\rho_j|
  =|\langle z_i-z_j,x_0-(z_i+z_j)/2\rangle|
     \le o(1)\|z_i-z_j\| .
$$
从而 $\operatorname{sd}(H_i-H_j)\ge0.9\|z_i-z_j\|\ge0.9s_{ij}$。对 $s_{ij}\ge u$，由标准正态密度小于 $0.4$ 可得指示事件概率大于 $1/3$。所以 $\Pr(N>1/4)\ge1/9$。若 $l+l'\le u/16$，至少一个索引不在 $J$ 的有序对在 $N$ 中的总权重至多为
$(l+l')(1+1/u)\le1/8$。故 $N>1/4$ 时，要么 $l+l'>u/16$，要么 $J$ 内极差至少为 $u/2$。两种情况在 (4) 中都至少给出 $\xi u/16$。

写 $\widehat B=\max(-au,B_0)$。在 $Q\le au/2$ 时，$-\widehat B(H)-\widehat B(-H)$ 非负，且在 $N>1/4$ 时至少为 $\xi u/16$。在其余情形总有下界 $-2Q$。由于 $\mathbb E Q^4\le C_2 u^4$（核心内各标准差不超过 $u$，用 Jensen 不等式），
$$
       \Pr(Q>au/2)=O(a^{-4}),\qquad
       \mathbb E[Q\mathbf1_{\{Q>au/2\}}]=O(u/a^3).
$$
由 $H$ 与 $-H$ 同分布得到 $\mathbb E\widehat B\le-c_2u/a$。最后 $\mathbb E R\le2u$，(1) 的修正为 $O(u/a^2)$，证明 (2)。

## 3　从平均偏移到正态概率

对任意固定 $K>0$，$\mathbb E e^{K R/u}$ 有一致上界。事实上把 $R/u$ 写为各 $|H_i|/s_i$ 的非负线性组合，系数和至多为 2，再用凸性，零标准差项略去。具体而言，用权重 $\pi_i s_i/(2u)$，余下的权重放在零点，即得上界 $\mathbb E e^{2K|N(0,1)|}$。特别地
$$
   \mathbb E[(1+c+|B|)B^2 e^{c|B|}]=O(a^3u^2)
$$
由 (2) 和 $a^2u\to0$ 得出。将 $G$ 的公式延伸到实轴，$s<0$ 时 $G(s)>1$。由 $x$ 独立于 $B$，以及 $|G''(c-y)|\le(c+|y|)g(c)e^{c|y|}$，
$$
 \Pr(x+B\ge c)\le\mathbb E G(c-B)
    \le G(c)+g(c)\big(-c_0u/a+O(a^3u^2)\big).
$$
用 $g(c)/G(c)\ge c$ 得 (3)。

## 4　适用于外部额外质量的确定性推论

设 $t=G(c)$，$0\le m\le G(a)-t$，这里 $c\ge a$ 且 $c=a+o(1/a)$。若一个权重为 $p\ge3/4$ 的组内集合全部满足
$$
          |Z_i|\ge z=G^{-1}(tp+m),
$$
则在 $R\le a/4$ 时，
$$
                   x+B\ge G^{-1}(t+m).                              \tag{5}
$$
确实，$z\ge a$，投影反向达标的项有 $|H_i|\ge a$，其权重至多 $R/a$。删掉这些项后剩下的集合 $I$ 权重至少为 $1/2$，所有成员有 $x+H_i\ge z$。另一方面，
$$
        z-G^{-1}(t+m)\ge t(1-p)/g(a)\ge \xi(1-p).
$$
这里 $t/G(a)\to1$ 且 $g(a)/G(a)\le a+1/a$。将 $I$ 代入 (1) 即得 (5)。$m$ 可以依赖全部数据。对于给定的 $a$，同一个 $B$ 同时控制所有这样的集合与 $m$。
