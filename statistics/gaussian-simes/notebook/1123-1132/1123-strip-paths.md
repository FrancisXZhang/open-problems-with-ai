# 1123　限制一个高斯坐标后，同号检验还剩多少余量

2026-12-15。解析证明草稿，待独立复核。目的是允许一整组权重趋于零。此时该组单独成功的门槛很高，但与另一组共同成功的门槛可能保持有界。本篇只处理单独成功。

## 1　结论

令 $X,Y_1,\ldots,Y_n$ 联合高斯、边际标准正态。允许奇异。组内已调号，写
$$
 r_i=\operatorname{Corr}(X,Y_i),\quad
 \rho_{ij}=\operatorname{Corr}(Y_i,Y_j)>0,\qquad
 s_{ij}=\sqrt{1-\rho_{ij}^2}.
$$
取正权重 $\omega_i$ 合计为 1。记 $G=2\bar\Phi,\ g=2\phi,\ \lambda=g/G,\ \beta=G(b)$。令 $S$ 表示存在组内非空子集 $J$，其成员同号且均满足 $|Y_j|\ge G^{-1}(\beta\omega(J))$。这里允许组内未入选的成员取任意符号。令
$$
 E=\{|X|<u\},\qquad P=\Pr(E),\qquad
 A_i=\Pr(E\mid |Y_i|\ge b),\quad W_i=\sum_j\omega_j s_{ij}.
$$

固定 $h<1$（$h\ge0$）及 $u_0>0$。若 $|r_i|\le h,\ u\ge u_0$，则存在只依赖 $h,u_0$ 的常数 $\epsilon,c>0$，使得 $\max s_{ij}\le\epsilon$ 且 $b$ 充分大时，
$$
 \boxed{\quad
 \Pr(S,E)\le\beta\sum_i\omega_i
             \left(A_i-c\,e^{-b^2/8} W_i
                                  \mathbf1_{\{|r_i|b\le u/4\}}\right).
       \quad}                                                     \tag{1}
$$
这里及下文 $\Pr(S,E)$ 表示交集概率。另有 $A_i\le P$。若再限定 $u\le u_1<\infty$，则有只依赖 $u_0,u_1,h$ 的 $c_1>0$ 使
$$
            P-A_i\ge c_1\min(1,b^2r_i^2).                        \tag{2}
$$
当 $u$ 有上界且 $\min_i|r_i|b\to\infty$ 时，$\max_i A_i\to0$。

## 2　截断正态的分位数路径

固定第 $i$ 行。按 $Y_i$ 的符号同时翻转所有变量，沿用原名，给定翻转后 $Y_i=y>0$ 以及 $E$。写 $\sigma_i=\sqrt{1-r_i^2}$。此时 $X$ 是限制在 $(-u,u)$ 的 $N(r_i y,\sigma_i^2)$。取同一个均匀随机数 $U\in(0,1)$ 生成每个 $y$ 下的条件分位数 $x(y)$。若正态均值增加 $t>0$，该分位数增加量在 $[0,t]$ 内。下界由两密度比递增得到。上界可先减去均值，截断区间的两个端点都向左平移 $t$，在原正态分布函数坐标中两个端点值均下降，二者之间固定比例的插值也下降。因此 $x(y)$ 连续，且对 $y'>y$，
$$
   |(x(y')-r_i y')-(x(y)-r_i y)|\le |r_i|(y'-y).
$$
高斯投影给出整条路径
$$
 Y_j(y)=\rho_{ij}y+k_j(x(y)-r_i y)+H_j,\qquad
 k_j=\frac{r_j-\rho_{ij}r_i}{\sigma_i^2},\qquad
 \operatorname{Var} H_j=s_{ij}^2-k_j^2\sigma_i^2 .
$$
用与 $U$ 独立的同一中心高斯向量 $H$ 即可，不要求其分量独立。因为 $|k_j|\le s_{ij}/\sigma_i$，对充分小的 $\epsilon$ 所有路径增量均至少为 $(y'-y)/2$。

记 $p_i(y)=\Pr(|N(r_i y,\sigma_i^2)|<u)$。它在 $y\ge0$ 不增，故
$$
 \int_T^\infty p_i(y)g(y)\,dy\le G(T) A_i \quad(T\ge b),
                   \qquad A_i\le P .                              \tag{3}
$$
翻转后 $y$ 连同限制 $E$ 的未归一化密度为 $g(y)p_i(y)$。这一步没有把限制后的联合分布当成高斯。

## 3　计算同号份额

固定路径，取包含 $i$ 的正向成功集的最大质量 $Q(y)$，质量定义为 $\beta\omega(J)$，空时记零。由上节，$Q$ 不减，首次正值在某个 $T\ge b$ 取得，且 $Q(T)\ge G(T)$。这是因为只有有限个集合，单项 $i$ 最终成功。给定样本若 $S$ 成立，取一个最大质量的同号成功集，对其中每个 $i$，翻转后含 $i$ 的最大质量正好等于该质量。故按行分摊并用 (3) 得
$$
 \begin{aligned}
 \Pr(S,E)&\le\beta\sum_i\omega_i
      \mathbb E_{U,H}\int_T^\infty \frac{p_i(y)g(y)}{Q(y)}\,dy\\
 &\le\beta\sum_i\omega_i(A_i-\mathbb E_{U,H}\Delta_i),\\
 \Delta_i&=\int_T^\infty
   (1-G(T)/Q(y))\,p_i(y)\frac{g(y)}{G(T)}\,dy\ \ge0 .
 \end{aligned}                                                     \tag{4}
$$
这与 [1098](../1098-1107/1098-group-radius.md) 的首次入选方法相同，但边际密度与路径都已改变。

## 4　对每一对成员计算损失

只取 $|r_i|b\le u/4$ 的行。对 $0\le y\le 3b$，残差 $x(y)-r_i y$ 是 $N(0,\sigma_i^2)$ 在包含 $[-u_0/4,u_0/4]$ 的区间上的截断分位数。故 $p_i(y)\ge c_2>0$。给定正或负任一符号，可取一个固定的 $U$ 区间，长度至少为 $c_3>0$，使该残差在整个 $[0,3b]$ 取指定符号，绝对值在 $[c_4,C]$。具体地，取 $0<c_4<u_0/8$，原正态分布在 $[c_4,2c_4]$ 及其相反区间的质量均至少为某个 $p>0$，对 $\sigma_i\in[\sqrt{1-h^2},1]$ 一致。正号可取 $U\in[1-p,1-p/2]$，负号可取 $U\in[p/2,p]$。取 $C$ 使原正态单边尾小于 $c_2p/2$ 即得上界。各常数不依赖 $u,b$。

对 $s=s_{ij}>0$，选使 $k_j(x(y)-r_i y)$ 非正的区间，再要求 $H_j$ 介于负的两倍标准差与负的一倍标准差之间，标准差为零时不用要求。由独立性，这一事件 $B_j$ 的概率至少为 $p_*>0$，并且在事件上对所有 $y\in[0,3b]$，
$$
      c_5 s\le \rho_{ij}y-Y_j(y)\le C_5 s.                       \tag{5}
$$
这里用 $s^2=k_j^2\sigma_i^2+\operatorname{Var}H_j$。另一方面，$T>2b$ 的概率一致趋零。在 $y=2b$ 时，给定该行数值而暂不截断，$Y_j$ 均值至少为 $1.8b$，标准差至多为 1，故未达 $G^{-1}(\beta/2)\le1.2b$ 的概率一致趋零。再除以 $p_i(2b)\ge c_2$ 即可加上截断。若未达标权重不超过一半，达标集包括 $i$ 且成功。由 Markov 不等式得所称结论，故 $\Pr(B_j,T\le2b)\ge p_*/2$。

令 $d=2(2b\epsilon^2+C_5\epsilon)$。在 $B_j,T\le2b$ 上，$Y_j(T)\le T-c_5s$，且 $Y_j(T+d)\ge T$，由 (5) 和路径斜率下界得到。在 $T$ 取达到 $Q(T)$ 的同一个集合 $J_0$。

* 若 $j\in J_0$，集合的门槛至多为 $T-c_5s$，所以 $1-G(T)/Q(T)\ge1-e^{-bc_5s}\ge c_6s$，其中用到 $\lambda(x)\ge x$。对这类 $j$ 取最大值，至少为它们的 $\omega_j c_6s_{ij}$ 之和。
* 若 $j\notin J_0$，所有满足上述条件的此类 $j$ 都可在 $T+d$ 同时加入，$Q(T+d)$ 至少增加它们的总质量。由 $Q\le\beta$，它们对 $1-G(T)/Q(T+d)$ 的贡献至少为它们的权重和，且可以和第一类合并取两者的较大值。

由单调性，对 $y\ge T+d$，括号因子至少为
$c_7\sum_j\omega_j s_{ij}\mathbf1_{B_j,T\le2b}$，其中 $s_{ij}=0$ 的项计零。缩小 $\epsilon$，对充分大的 $b$ 有 $d\le b/100$。在 $T\le2b$ 时只积分到 $T+d+1/b<3b$，用 $\lambda(x)\le x+1/x$ 及 $\lambda(x)\ge b$，有
$$
 \frac{G(T+d)-G(T+d+1/b)}{G(T)}
       \ge (1-e^{-1})e^{-3bd}\ge (1-e^{-1})e^{-b^2/8}.
$$
故 (4) 中 $\mathbb E\Delta_i\ge c e^{-b^2/8}W_i$，证毕 (1)。

## 5　有限条带内的边际损失

在 $u_0\le u\le u_1$ 时，标准差从 1 改为 $\sigma_i$ 在中心区间概率上造成的变化至多 $C r_i^2$，由标准差有正下界和求导得到。标准差固定为 $\sigma_i$，均值从 0 改为 $v\ge0$ 造成的减少至少为 $c_8\min(v^2,1)$。事实上该减少量对 $v$ 的导数为
$$
  \{\phi((u-v)/\sigma_i)-\phi((u+v)/\sigma_i)\}/\sigma_i ,
$$
在 $0<v\le1$ 时除以 $v$ 后连续延拓到零，且在相应紧集上严格为正。因此当 $|r_i|b\le K$（$K\ge1$ 固定）时，由 $A_i\le p_i(b)$，
$$
    P-A_i\ge c_8\min(b^2r_i^2,1)-Cr_i^2
           \ge (c_8-CK^2/b^2)\min(b^2r_i^2,1).
$$
当 $|r_i|b>K$，取 $K>u_1$ 充分大使 $\bar\Phi(K-u_1)<\Pr(|X|<u_0)/2$，此时 $A_i\le\bar\Phi(K-u_1)$。得到 (2)，也给出最后的极限。
