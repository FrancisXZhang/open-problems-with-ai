# 1150　一个代表和多个同阶小权重，过渡区间的不拒绝概率

2026-12-15。解析证明草稿，待独立复核。这里先把 [1149](1149-exterior-lifting.md) 的大组取为一项 $X$，允许任意固定数目的外部项。

## 1　欲排除的序列

令 $k\ge1$ 固定，$X,Y_1,\ldots,Y_k$ 联合高斯，各边际标准正态。取
$$
 \begin{gathered}
 G=2\bar\Phi,\quad g=2\phi,\qquad
 \alpha=G(a)\ge\alpha_0>0,\quad \alpha<1,\quad D=1-\alpha,\qquad
 \beta=G(b)\to0,\\
 t_X=\alpha-\beta,\quad t_i=\beta\omega_i,\qquad
 \sum_i\omega_i=1,\quad\omega_i\ge\nu>0,\qquad
 r_i=\operatorname{Corr}(X,Y_i),\quad |r_i|\le h<1 .
 \end{gathered}
$$
$t$ 表示权重乘以水平，称为质量。固定 $\alpha_0,\nu,h$，包括 $a\to0$ 的情形。外部项间可任意相关。令 $F$ 为任一非空集成功的事件，成功指所有成员的双侧 p 值均不超过该集总质量。$S$ 为外部单独有成功集，$E=\{|X|<a\}$。若 $c=G^{-1}(\alpha-\beta)$，则
$$
     \alpha-\Pr(F)
        =\Pr(F^c,\ a\le|X|\le c)-\Pr(S,E).                           \tag{1}
$$
因为 $|X|>c$ 必然拒绝，$|X|<a$ 时只可能由外部单独拒绝。端点无原子。

后续几篇反设存在 $\Pr(F)\ge\alpha$ 且至少一对相关绝对值在 $(0,1)$ 的序列。可以取子列，使 $a$、所有 $\omega_i$ 及相关均收敛。下标集划分成若干类，若两外部项相关绝对值趋于 1 则同类。由均方三角不等式这是等价关系，可在每类内调号，使同类的相关均趋于 1。类之间的相关绝对值极限严格小于 1。记
$$
   \sigma_i=\sqrt{1-r_i^2},\qquad
   V_i=(Y_i-r_i X)/\sigma_i,\quad
   \rho'_{ij}=\operatorname{Corr}(V_i,V_j).
$$
同类 $\rho'_{ij}\to1$，因为 $\sigma_i$ 有固定正下界。

## 2　过渡区间下界

记 $\mathcal P=\Pr(F^c,\ a\le|X|\le c)$。将证存在固定 $c_0>0,C>0$ 使
$$
       \frac{\mathcal P}{D\beta}\ge
          \sum_i\omega_i\big[\max(c_0,1-C r_i^2)-C\beta\big].         \tag{2}
$$
这一步不需区分类别。写 $|X|=z(t)=G^{-1}(\alpha-\beta t)$，$0\le t\le1$，对应测度 $\beta\,dt$。将所有项随 $X$ 一起翻转。$a$ 有固定上界，$c-a=O(\beta)$，故
$$
      z'(t)=\beta/g(z(t)),\qquad
             \max z'/\min z'\le1+C\beta .
$$
在每个样本定义
$$
 M_m(t)=\sum_i\omega_i\mathbf1_{\{|Y_i(t)|<z(m)\}},\qquad
 \mathcal G=\{t:\ M_m(t)>m\text{ 对所有 }0\le m\le t\}.
$$
如 [1133 第 3 节](../1133-1142/1133-first-failure.md)，$\mathcal G$ 排除包含 $X$ 的成功集。把位于 $\mathcal G$ 的样本按 $\omega_i\mathbf1_{\{|Y_i|<a\}}/M_0(t)$ 分摊给各行。还需排除 $S$。

固定行 $i$ 及 $Y_i=s\in(-a,a)$。给定 $X=z(t)$ 时该行密度为
$$
    f_{i,t}(s)=\frac1{\sigma_i}\phi\big((s-r_i z(t))/\sigma_i\big).
$$
用同一向量 $K$ 实现条件路径
$$
     Y_j(t)=r_j z(t)+\sigma_j\rho'_{ij}
                     \frac{s-r_i z(t)}{\sigma_i}+K_j .
$$
$K$ 是投影到 $(X,V_i)$ 后的正交余项。对 $z(t)$ 的斜率绝对值至多 $1/\sigma_i$，由向量 $(r_j,\sigma_j\rho'_{ij})$ 的长度至多 1 及 $(1,-r_i/\sigma_i)$ 的长度为 $1/\sigma_i$ 得到。对每个固定的 $K$，取 $\mathcal G$ 首次失效时刻 $T$ 和见证 $m\le T$。存在性同 1133 第 1 节，$t=1,m=1$ 必失效。因行 $i$ 始终在 $(-a,a)$，$m\ge\omega_i>0$。在
$$
              T-\sigma_i m/(1+C\beta)\le t<T
$$
上，任何项的移动不超过 $z(m)-a$，故 $M_0(t)\le M_m(T)\le m$。于是 $\int_{\mathcal G}dt/M_0(t)\ge \sigma_i/(1+C\beta)$。

再舍去路径上任一时刻存在 $|Y_j(t)|\ge b$ 的情况。其概率为 $O(\beta)$，对 $s,i$ 一致。实际上令 $\ell$ 为该项在 $(X,V_i)$ 平面上的投影长度，路径均值绝对值至多 $C\ell$，余项标准差为 $\sqrt{1-\ell^2}$。当 $\ell<1$ 时
$$
       \frac{(b-C\ell)^2}{1-\ell^2}\ge b^2-C^2
$$
由 $(b\ell-C)^2\ge0$ 得到。用正态尾比 $G(\sqrt{b^2-C^2})/G(b)=O(1)$ 即可，此式可对 $u\le g(u)/G(u)\le u+1/u$ 积分。$\ell=1$ 时最终无贡献。有限并集得证。舍去整条路径后，只在保留路径上应用前述积分下界。

现在 $\int_{-a}^a\inf_t f_{i,t}(s)\,ds\ge c_1 D$，因相关有界且 $s,z(t)$ 有界。更精细地，这个积分至少为 $D(1-C r_i^2-C\beta)$。先用 $t=0$ 作比较，密度随 $z(t)$ 的变化为 $O(\beta)$，乘上长度 $2a=O(D)$。再在 $r_i=0$ 处对 $f_{i,0}$ 展开，一阶项关于 $s$ 为奇函数，二阶导数有界。用 $\sigma_i\ge1-r_i^2$，对每行乘上 $\beta\omega_i$ 再相加即得 (2)。

## 3　外部项与 $X$ 的相关首先必须趋于零

对每个类 $L$ 写 $q_L=\sum_{i\in L}\omega_i,\ \beta_L=\beta q_L$，$S_L$ 表示只用这个类的成员成功，使用原质量。若两类各有一项绝对值至少为 $b$，给定 $|X|<a$ 的概率是 $o(\beta)$。事实上给定 $X=x,\ |x|\le a$，这两个观测任意带符号和的均值有界，方差至多 $2+2h'<4$，其中 $h'<1$ 是不同类之间相关绝对值的固定上界。用门槛 $2b$ 的正态尾界即得。故
$$
                  \Pr(S,E)\le\sum_L\Pr(S_L,E)+o(D\beta).            \tag{3}
$$

类内 $r_i$ 有共同极限，若该极限非零，则 $\Pr(S_L,E)=o(D\beta)$，对每项在给定 $X=x$ 下用方差远离 1 的正态尾界即可。对其余类，有
$$
 \frac{\Pr(S_L,E)}{D\beta_L}
      \le 1-c_2\sum_{i\in L}\frac{\omega_i}{q_L}
                              \min(1,b^2 r_i^2)+o(1) .              \tag{4}
$$
可直接对各单项边际取 [1134 第 2 节](../1133-1142/1134-central-paths.md) 的损失估计，该证明对固定有界的 $a$ 同样适用，详见下一篇。对同号成功集用 [1123 第 2、3 节](../1123-1132/1123-strip-paths.md) 的分位数路径。若有异号同时入选，则有一对同类项之差绝对值至少为 $2b$，其条件均值有界且方差一致趋零，故代价为 $o(D\beta)$。

若某类的 $r_i$ 极限非零，(2) 中该类贡献至少为 $c_0 q_L-o(1)$，而 (3) 中该类贡献趋零。其余各类可用 (4)。由 (1) 矛盾。于是全部 $r_i\to0$，再由 (1) 至 (4) 及 $\omega_i\ge\nu$ 可知
$$
                       b R\to0,\qquad R=\max_i|r_i| .
$$
