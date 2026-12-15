# 1151　假设存在反例，先逼出指数小的组内差异

2026-12-15。解析证明草稿，待独立复核。沿用 [1150](1150-many-light.md) 的记号。对同类 $i,j$ 记
$$
           d_{ij}=\sqrt{1-(\rho'_{ij})^2},\quad
           d=\max_{\text{同类 }i,j} d_{ij}.
$$
单项类允许 $i=j$。这里测量的是去掉 $X$ 分量后的差异。将证在 1150 的反证序列上，存在 $\gamma>0$ 使最终
$$
                         R+d\le e^{-\gamma b^2}.                     \tag{1}
$$

## 1　边际与同号路径

设 $A$ 是 $a$ 的固定上界。定义 $p_i(y)=\Pr(|N(r_i y,\sigma_i^2)|<a)$，$y\ge0$。这是不增函数。对 $b_L=G^{-1}(\beta_L)\ge b$，
$$
   A_i=\Pr(E\mid |Y_i|\ge b_L)\le p_i(b),\quad
                  D-A_i\ge cD\min(1,b^2 r_i^2).                     \tag{2}
$$
事实上在 $[-a,a]$ 上把标准差 1 换成 $\sigma_i$ 所引起的概率误差至多 $C a r_i^2$，因为标准差有固定正下界。把均值从 0 移到 $v\in[0,1]$ 引起的减少量导数为
$$
   \frac{2}{\sqrt{2\pi}\sigma_i}
         e^{-(a^2+v^2)/(2\sigma_i^2)}\sinh(av/\sigma_i^2)
                 \ge c a v .
$$
较大 $v$ 用单调性。对 $b|r_i|\le K$，$K\ge1$ 固定，$C a r_i^2$ 可由上述损失吸收。否则 $p_i(b)\le C a\exp(-(K-A)^2/2)$，先将 $K>A$ 取充分大即可。这里 $a$ 与 $D$ 可比。这证明 1150 式 (4) 中用到的边际估计。

对类 $L$ 和其中一行 $i$，把全部变量按 $Y_i$ 的符号翻转并令 $y=|Y_i|$。在事件 $E$ 下，固定一个均匀分位数，记 $x(y)$ 为 $N(r_i y,\sigma_i^2)$ 在 $(-a,a)$ 上的截断分位数。按 [1123 第 2 节](../1123-1132/1123-strip-paths.md) 在同一概率空间写
$$
   Y_j(y)=\rho_{ij} y+k_j(x(y)-r_i y)+H_j,\quad
   \rho_{ij}=\operatorname{Corr}(Y_i,Y_j),\quad
   k_j=(r_j-\rho_{ij}r_i)/\sigma_i^2 .
$$
$H$ 与分位数独立，$\operatorname{sd} H_j=\sigma_j d_{ij}$，$k_j=o(1)$ 在同类内一致。均值增加 $v$ 时，截断分位数移动量在 $[0,v]$，分别由密度比单调以及减去均值后的区间端点同向移动得到。因此同类路径的增量斜率最终至少为 $1/2$。

固定该行的路径，令 $Q(y)$ 为含 $i$ 的正向成功集的最大质量，只在类内考虑，不存在时记零。它不减，首次成为正值的位置 $T$ 满足
$$
      b_L\le T\le G^{-1}(\beta\omega_i)=b+O(1/b),\qquad Q(T)\ge G(T).
$$
上界用单项可成功和 $\omega_i\ge\nu$，下界用类总质量。令 $S_L^+$ 表示存在同号成功集，允许整个集合取任一符号。选择质量最大的同号成功集，在其中按质量比例分摊，即得
$$
 \begin{aligned}
    \Pr(S_L^+,E)&\le\sum_{i\in L}\beta\omega_i
                           (A_i-\mathbb E\Delta_i),\\
    \Delta_i&=\int_T^\infty (1-G(T)/Q(y))\,p_i(y)g(y)\,dy/G(T)\ge0 .
 \end{aligned}                                                       \tag{3}
$$
实际分摊的集合内每个 $Q$ 等于该集质量，其他行非负。把 $1/Q(y)$ 写为 $[1-(1-G(T)/Q(y))]/G(T)$，用 $p_i$ 不增即得 (3)。式 (2)、(3) 不要求 $bR\to0$。

## 2　一对成员的额外损失

从这里开始用 $bR\to0$。若 $d>0$，选达到最大值的一对 $i,j$，记 $s=\sigma_j d$。先设
$$
                         s\ge4b|k_j r_i| .                           \tag{4}
$$
可以取固定正概率的分位数范围，使 $k_j x(y)\le0$ 对所有 $0\le y\le 2b$ 成立。事实上在此范围内截断前的密度在 $[-a,a]$ 上有固定正下界及有限上界，两个半区间各有固定正比例。另取 $-2s\le H_j\le-s$，概率仍有固定正下界。于是
$$
        s/2\le T-Y_j(T)\le 2b(1-\rho_{ij})+
                       |k_j|(A+2bR)+2s=o(b).
$$
右端取两倍记作 $l$，与路径无关。若 $T$ 时达到 $Q(T)$ 的集合含 $j$，其门槛至多为 $T-s/2$，所以 $1-G(T)/Q(T)\ge 1-e^{-bs/2}\ge c d$。否则在 $T+l$ 时可将 $j$ 加入，故 $1-G(T)/Q(T+l)\ge\beta\omega_j/\beta_L\ge\nu$。由单调性，两个分支都在 $[T+l,T+l+1/b]$ 保留至少 $c d$ 的因子。

在此段 $p_i(y)\ge cD$。由 $u\le g(u)/G(u)\le u+1/u$，
$$
           \frac{G(T+l)-G(T+l+1/b)}{G(T)}
                    \ge (1-e^{-1})e^{-3b l}.
$$
因 $l=o(b)$，对任意固定 $\zeta>0$，最终 $\mathbb E\Delta_i\ge cD d e^{-\zeta b^2}$。若 (4) 不成立，则直接有 $d\le C b R^2$。

## 3　合并

存在 $\lambda>0$，使 1150 式 (3) 中跨类事件的代价至多为 $C D\beta e^{-\lambda b^2}$，这是该处条件正态尾估计的严格指数差。类内异号同时入选的代价也满足此界。类数为 1 时只需后一估计。可先缩小 $\lambda$，使 $\beta\le e^{-\lambda b^2}$。

由 1150 式 (1)、(2) 以及本篇 (2)、(3)，反证假设迫使
$$
        c b^2 R^2+\sum_i\omega_i\mathbb E\Delta_i/D
               \le C(R^2+\beta+e^{-\lambda b^2}).
$$
左边的第一项吸收 $C R^2$。若 $d>0$ 且 (4) 成立，取 $\zeta=\lambda/2$ 并利用 $\omega_i\ge\nu$，即得 $d\le C e^{-\lambda b^2/2}$。另一分支 $d\le C bR^2$ 也足够。由此得到 (1)。尚需进一步把 $d$ 与 $\beta$ 比较，(1) 中 $\gamma$ 可能很小。
