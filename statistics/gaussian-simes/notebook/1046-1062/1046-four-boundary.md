# 1046　四个检验中，如何只为真正改变门槛的另外两项付出误差

2026-12-15。解析证明草稿，待独立复核。考虑 $Z\sim N_4(0,R)$，边际标准正态。令
$$
 G=2\bar\Phi,\quad g=2\phi,\quad\lambda=g/G,\quad z_q=G^{-1}(q),\quad
 p_i=G(|Z_i|),\qquad t=\alpha/4,\qquad 0<\alpha\le 1/20 .
$$
$F$ 表示至少一个 $p_{(k)}\le kt$ 的概率。用 $l_k=z_{kt}$，特别记 $z=l_4,\ b=l_2$。以下先假定 $R$ 正定。此处另外两项不必独立于目标的两项，也可彼此相关。因此不直接使用 [1029](../1029-1034/1029-exchange-pair.md) 的配置概率。

## 1　按门槛分解

记 $S_i$ 为最大成功集内第 $i$ 项的份额，入选时等于入选数的倒数，否则为零。非空集合成功是指成员的 p 值都不超过该集合大小乘 $t$。成功集的并仍成功，故 $F=\sum_i \mathbb E S_i$。

对一条有向边 $i,j$，调号使 $R_{ij}=r=|R_{ij}|$，置 $\sigma^2=1-r^2$。用余下两项的值算出 $U,W$，分别为强制一项或两项时能达到的最大总项数。即强制 $d$ 项时，
$$
       Q(d)=d+\max\{|T|:\ p_v\le(d+|T|)t\ (v\in T)\},
           \qquad U=Q(1),\quad W=Q(2).
$$
$T$ 遍历余下两项的子集。$1\le U<W\le4$。强制 $i$ 时，若 $p_j\le Wt$，总数为 $W$，否则为 $U$。

写 $A_q(x)=\min(1,G(x)/(qt))$。给定 $Z_i=x,Z_j=\pm l_k$ 的另外两项分布记作 $P_\pm$，省略其对 $x,k,i,j$ 的依赖。定义
$$
 J_k=(A_U(x)-A_k(x))\mathbf1_{\{W=k\}},\quad M_\pm=\mathbb E_\pm J_k,
 \qquad f_\pm=\phi((l_k\mp rx)/\sigma)/\sigma .
$$
则由 [79 式 (1)](../051-100/79-boundary-shares.md) 或 [790 第 1 节](../788-797/790-weighted-boundary.md)，
$$
 \alpha-F=t\sum_{i\ne j}D_{ij},\qquad
 D_{ij}=\sum_{k=2}^4 r\int_{l_k}^\infty
            \big[(f_+-f_-)M_+ +f_-(M_+-M_-)\big]\,dx. \tag{1}
$$
具体地，强制 $i$ 的总数为 $Q$ 时，恢复该项得到 $S_i=\mathbf1_{\{p_i\le Qt\}}/Q$。给定 $Z_i=x$ 的其余正态密度随 $x$ 按相关向量平移。用 $-A'_Q(x)$ 积分求 $\mathbb E S_i/t$，对 $x$ 分部积分，再对其他各坐标积分，按 $W$ 分组就得到 (1)。每一边可分别调号。第一项非负，第二项可正可负。

## 2　只依赖单个额外坐标的界

写 $Y_1,Y_2$ 为余下两项。令
$$
  B=\{W\ne2\},\quad B_k(v)=\{l_k\le |Y_v|<l_{k-1}\}\quad(k=3,4).
$$
在 $k=2$ 时 $M_\pm=(A_1-A_2)(1-P_\pm(B))$，其中
$$
 B\ \subseteq\ \bigcup_v \{|Y_v|\ge l_4\}.
$$
于是 $M_+-M_-\ge-(A_1-A_2)\sum_v P_+(|Y_v|\ge l_4)$。在 $k=3,4$ 时有
$$
 M_-\ \le\sum_{v=1}^2\left[
 \frac{A_{k-1}-A_k}{k-2}\,P_-(|Y_v|\ge l_k)
 +(A_1-A_{k-1})P_-(B_k(v))\right]. \tag{2}
$$
事实上 $W=3$ 要求一项通过 $3t$ 而另一项未通过 $4t$。$W=4$ 要求两项均通过 $4t$。在 $W=k$ 时恰有 $k-2$ 项通过 $kt$，若其中每项都通过 $(k-1)t$，就有 $U=k-1$。所以 (2) 的第二笔只需计入落入一个窄区间的项。式 (2) 在 $W\ne k$ 的样本上也给出非负上界。

## 3　积分尺度

记 $p=G(x)/(kt)\in(0,1]$，写 $a_i(p)=\min(1,kp/i)$，则 $A_i(x)=a_i(p),\ a_k(p)=p$，且 $-dx=dp/(p\lambda(x))$。用以 $t b^2$ 为单位的有向贡献。因 $x\ge l_k$、$\lambda$ 递增，
$$
  \frac{r f_-}{t b^2\lambda(x)}
        \le \frac{k r}{2\sigma b^2}e^{-l_k^2r/(1-r)}. \tag{3}
$$
在 $k=2,\ 0<r\le1/2$ 时，[962 式 (1)](../961-967/962-paired-density.md) 给出
$$
   \frac{r(f_+-f_-)}{t b^2\lambda(x)}\ge2r^2
       \quad\text{当 }p\ge p_0,\qquad
   p_0=\begin{cases}1/64&r\le1/4,\\1/8&r>1/4.\end{cases} \tag{4}
$$
其中 $1/64$ 这一扩展可按该篇第 1 节直接核对。$b>2.23$，故 $r x/b\le\sqrt{1+2\log(64)/2.23^2}/4<1/2$，只用其中 $w\le2$ 或 $w\ge2,\ q\le1/2$ 的两种比较即可。零相关边直接给零。

下两篇分别处理最大相关绝对值不超过 $0.10$ 的情况和 $0.10$ 到 $0.50$ 的情况。对后者，把 (2) 的每个加项记入含有相应第三个标签的三角形。三角形只是分配上下界的方式，未作任何独立性假设。
