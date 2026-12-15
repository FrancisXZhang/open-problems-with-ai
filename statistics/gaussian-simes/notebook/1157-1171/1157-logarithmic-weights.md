# 1157　外部权重比例可趋零时，先保留指数尺度的分离

2026-12-15。解析证明草稿，待独立复核。目标是放宽 [1155](../1143-1156/1155-fixed-exceptions.md) 中对外部最小权重比例的要求。这里采用 [1150](../1143-1156/1150-many-light.md) 的代表检验及记号，并逐项检查改变权重条件后的估计。

## 1　反证序列

固定 $k\ge1,\ 0<\alpha_0<1,\ 0\le h<1$。$X,Y_1,\ldots,Y_k$ 联合高斯，各边际标准正态，$r_i=\operatorname{Corr}(X,Y_i)$ 满足 $|r_i|\le h$。记
$$
 \begin{gathered}
       G=2\bar\Phi,\quad g=2\phi,\quad
       \alpha=G(a)\in[\alpha_0,1),\quad D=1-\alpha,\qquad
       \beta=G(b)\to0,\\
       t_X=\alpha-\beta,\qquad t_i=\beta\omega_i>0,\qquad
           \sum_i\omega_i=1,\qquad \xi=\min_i\omega_i.
 \end{gathered}
$$
$t$ 表示原权重乘以水平。新条件为
$$
        \boxed{\quad \frac{\log(1/\xi)}{\log(1/\beta)}\to0 .\quad}    \tag{1}
$$
即 $\xi=\beta^{o(1)}$。允许 $\xi\to0$。例如可取 $\xi=\exp(-\sqrt{\log(1/\beta)})$ 分配给其中一项，其余等分（$k\ge2$）。由正态尾估计，$\log(1/\beta)\sim b^2/2$。下文的 $\beta^{p+o(1)}$ 表示某列正数，其对数除以 $\log\beta$ 趋于 $p$。例如用它作上界时，对每个固定 $\eta>0$ 最终可以换成较大的 $\beta^{p-\eta}$。

记 $F$ 为存在非空成功集，成功表示成员的双侧 p 值都不超过该集合总质量。$S$ 是外部单独存在成功集的事件，$E=\{|X|<a\}$。反设 $\Pr(F)\ge\alpha$，且每个模型中均有一对相关绝对值在 $(0,1)$。取子列使水平、全部相关收敛。将外部项按相关绝对值趋于 1 分成类，类内调号使相关趋于 1。记
$$
 \begin{gathered}
 \sigma_i=\sqrt{1-r_i^2},\quad V_i=(Y_i-r_iX)/\sigma_i,\qquad
 \rho'_{ij}=\operatorname{Corr}(V_i,V_j),\qquad R=\max_i|r_i|,\\
 d_{ij}=\sqrt{1-(\rho'_{ij})^2},\quad
 d=\max_{i,j\text{ 同类}}d_{ij},\quad
 \Delta r=\max_{i,j\text{ 同类}}|r_i-r_j|,\qquad B_0=d+a\Delta r .
 \end{gathered}
$$
一个类 $L$ 的比例为 $q_L=\sum_{i\in L}\omega_i$，质量为 $\beta_L=\beta q_L$，只用该类的成功事件记为 $S_L$。$b_L=G^{-1}(\beta_L)$。由 (1) 及
$$
            s\le g(s)/G(s)\le s+1/s\qquad(s>0)
$$
有 $b\le b_L\le G^{-1}(\beta\xi)=b(1+o(1))$。以下常数可随所取子列改变，但不能依赖 $\xi$ 的正下界。

## 2　哪些估计可以直接保留

令 $c=G^{-1}(\alpha-\beta),\ \mathcal P=\Pr(F^c,\ a\le|X|\le c)$。由 1150 式 (1)、(2)，
$$
 \alpha-\Pr(F)=\mathcal P-\Pr(S,E),\qquad
 \frac{\mathcal P}{D\beta}\ge
    \sum_i\omega_i\left[\max(c_0,1-C r_i^2)-C\beta\right]             \tag{2}
$$
对某固定 $c_0>0$ 成立。分摊时行 $i$ 的首次失效见证 $m\ge\omega_i>0$，所用时间长度与 $m$ 成比例，积分中恰有 $1/m$ 下界。因此 (2) 不需要一致的 $\omega_i$ 下界。

记 [1151 式 (3)](../1143-1156/1151-light-scales.md) 中对类内同号成功得到的非负损失为 $\Delta_i$。其分位数路径及边际估计只用 $a$ 有界、$|r_i|\le h$、类内相关趋于 1。首次正值的位置 $T$ 仍有
$$
              b_L\le T\le G^{-1}(\beta\omega_i)\le b(1+o(1)).
$$
故原证明依然给出
$$
     \frac{\Pr(S_L,E)}{D\beta}\le
       \sum_{i\in L}\omega_i\big[1-c_1\min(1,b^2r_i^2)
                         -\mathbb E\Delta_i/D\big]+O(e^{-N b^2})      \tag{3}
$$
对任何固定 $N>0$ 最终成立。这里的误差来自异号入选，条件于 $X=x,\ |x|<a$，某一对的差绝对值至少为 $2b$，其均值有界且方差趋零。若类内 $r_i$ 的共同极限非零，用更强的 $\Pr(S_L,E)/(D\beta)=O(e^{-\lambda b^2})$，因为这时给定 $X=x$ 后类内各项的方差有统一小于 1 的上界。跨类成功只须另加 $C D\beta e^{-\lambda b^2}$，如 1150 第 3 节对两个带符号项之和使用正态尾界。$\lambda>0$ 可先取得充分小。

对 $r_i\to0$ 的各行，(3) 中的 $c_1\min(1,b^2r_i^2)$ 最终至少为 $2C r_i^2$。所以若有非零极限的类，由 (2)、(3) 得 $c_0\xi\le C(\beta+e^{-\lambda b^2})$，与 (1) 矛盾。由此 $R\to0$，并有
$$
   c_2\xi\min(1,b^2R^2)+\sum_i\omega_i\mathbb E\Delta_i/D
                         \le C(\beta+e^{-\lambda b^2}).              \tag{4}
$$
特别地，存在 $\lambda'>0$ 使得最终 $R\le e^{-\lambda' b^2}$。

## 3　保留一次类内差异损失

对 $d>0$ 取达到最大值的同类对 $i,j$。按 1151 第 2 节，记 $s=\sigma_j d$，$k_j=(r_j-\rho_{ij}r_i)/\sigma_i^2$，其中 $\rho_{ij}$ 是原观测间相关。若 $s<4b|k_j r_i|$，则 $d\le C bR^2$。否则在该节的固定正概率路径上有 $s/2\le T-Y_j(T)\le l/2$，其中 $l=o(b)$ 可取与路径无关。这里仅需 $T\le2b$。已入选的情况给括号 $1-G(T)/Q(T)$ 至少为 $c d$。未入选时移动到 $T+l$ 后给出的下界改为 $\omega_j/q_L\ge\xi$。故这两种下界均至少为 $c\xi d$。

在 $[T+l,T+l+1/b]$ 上积分，因 $bR\to0$，截断概率至少为 $cD$。该段的正态尾比至少为 $(1-e^{-1})e^{-3b l}$。故 (4) 左端至少为 $c\xi^2 d e^{-3b l}$。由 (1)，存在 $\gamma>0$ 使最终
$$
                         R+d\le e^{-\gamma b^2}.                     \tag{5}
$$
若 $d=0$，(5) 直接由 (4) 得出。

## 4　更精确的类内估计

按 [1152](../1143-1156/1152-light-dispersion.md) 选一对使 $d_{ij}+a|r_i-r_j|\ge B_0/2$，并令 $|r_i|\le|r_j|$。当 $B_0>0$，该篇构造给出 $c B_0\le T-Y_j(T)\le o(1/b)$ 的固定正概率事件。由于 (5)，$bB_0=o(\xi)$，故在未入选分支中，移动后给出的下界 $\xi$ 最终也足以给 $c b B_0$。行 $i$ 的比例至少 $\xi$。结合 (3)，得到
$$
 \frac{\sum_L\Pr(S_L,E)}{D\beta}
   \le 1-c_3\sum_i\omega_i b^2 r_i^2-c_3 \xi b B_0+O(e^{-3b^2}).
                                                                         \tag{6}
$$
$B_0=0$ 时同式成立。注意这里保留各行的边际损失，后面用来吸收每行带 $r_i^2$ 的误差。
