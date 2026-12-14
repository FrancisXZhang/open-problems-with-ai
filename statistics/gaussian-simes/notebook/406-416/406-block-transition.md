# 406　许多高斯组的过渡区间与 Simes 等号条件

2026-12-14。局部解析证明草稿，待独立复核。第 [404](../398-405/404-crossing-profile.md) 篇没有决定突变附近是否会短暂越界。本组在下面的矩阵族中直接处理这个问题，不要求第 399 篇的全体指数平均条件。一般猜想尚未解决。

## 1　矩阵条件和结论

令 $m\to\infty$，$T=\log m$，$Z\sim N(0,R)$，$R$ 为任意半正定相关阵。把下标分成若干组 $g$，大小 $n_g$，记
$$
 \beta_g=n_g/m,\qquad L_g=\log(1/\beta_g),\qquad
 q_g\in[0,1),\quad \sigma_g=\sqrt{1-q_g}.
$$
允许先把各项单独乘确定的正负号。设存在固定 $C<\infty$ 使
$$
 \begin{aligned}
 |R_{ij}-q_g|&\le C(1-q_g)/T &&(i\ne j,\ i,j\in g),\\
 |R_{ij}|&\le C/T &&(i,j\text{ 分属不同组}),\\
 \min_g \sigma_g\sqrt{L_g}/(\log T)^2&\longrightarrow\infty .
 \end{aligned}\tag{1}
$$
单项组可取 $q_g=0$。组可以不等大，$q_g$ 也可不同。记 $g(i)$ 为下标所属的组。以下组间求和取有序对。定义
$$
 v=\frac{T^2}{m^2}\sum_{g(i)\ne g(j)}R_{ij}^2,\qquad
 \theta=\sum_g\beta_g\,
 \Phi\left(\frac{\sqrt{2L_g}-\sqrt{2q_g T}}{\sigma_g}\right).
 \tag{2}
$$
取 $p_i=2\bar\Phi(|Z_i|)$，写 $F_R(\alpha)=\Pr(\exists k:p_{(k)}\le k\alpha/m)$。令 $\alpha$ 随系统在 $(0,1)$ 的一个固定闭区间中变化。

**结论。** 在 (1) 下有
$$
 \begin{gathered}
 F_R(\alpha)/\alpha\le 1+o(1),\\
 v\to0\quad\Longrightarrow\quad F_R(\alpha)/\alpha=\theta+o(1),\\
 \boxed{\quad F_R(\alpha)/\alpha\to1
       \quad\Longleftrightarrow\quad v+1-\theta\to0 .\quad}
 \end{gathered}\tag{3}
$$
特别地，若 $\liminf(v+1-\theta)>0$，则有 $c>0$ 使充分大的系统在整个给定水平区间满足 $F_R(\alpha)\le(1-c)\alpha$。否则可取逼近或超过 1 的子列，与 (3) 矛盾。若 $v+1-\theta\to0$，这里不能排除比值略大于 1。所有误差都可沿任意这样的水平序列使用，未给出维数起点。

## 2　证明安排与背景

从第 [407](407-trimmed-groups.md) 篇开始，删去共同投影过大的组，控制删去部分的全程贡献。第 [408](408-pair-path.md) 篇用四维高斯密度控制两个不同组在不同门槛的乘积积分。第 [409](409-finite-mesh.md) 篇把所有较早门槛压缩成固定个数的检查点，得到第一行。第 [410](410-block-deficit.md) 篇证明逼近等号迫使 $v\to0$。第 [411](411-poisson-thinning.md) 篇计算 $v\to0$ 时的极限，补齐 (3)。第 [412](412-spectral-truncation.md) 至 [414](414-block-formula.md) 篇给出一般组间相关下的低维积分公式。第 [415](415-nonmonotone.md) 篇用它反驳一条更强的单调性命题，第 [416](416-explicit-loss.md) 篇给出渐近余量的显式下界。

等大、组间独立、严格组内等相关时，可用一个组因素和逐项独立噪声写出两层高斯场。相关的单侧极值问题已有研究。[Bovier 与 Kurkova (2004)，定理 1.1，页 441–442](https://www.numdam.org/article/AIHPB_2004__40_4_439_0.pdf#page=3) 给出了固定层数的极值点过程。在其两层临界情形，强度常数由一个中心正态变量落入半轴的概率给出，即 $1/2$。这里还需处理双侧检验、随规模变化的参数、组间相关，以及任何固定数目最小 p 值以外的排名。本组不依赖该极值定理，也未核定文献优先权。

## 3　只用相关阵构造组投影

称 $n_g\ge T$ 且 $q_g T\ge L_g/4$ 的组为需截断的组。其余各组保留全部项。需截断的组中取
$$
 \bar Z_g=n_g^{-1}\sum_{i\in g} Z_i,\quad
 X_g=\bar Z_g/\sqrt{\operatorname{Var}(\bar Z_g)},\quad
 a_i=\mathbb E Z_i X_g,\quad s_i=\sqrt{1-a_i^2},\quad
 E_i=(Z_i-a_i X_g)/s_i .
$$
对该组的任意 $i$，$\operatorname{Cov}(Z_i,\bar Z_g)$ 与 $\operatorname{Var}(\bar Z_g)$ 都等于 $q_g+O(\sigma_g^2/T)$。因 $q_g T\ge L_g/4\to\infty$，一致有
$$
 a_i=\sqrt{q_g}+O\!\left(\frac{\sigma_g^2}{T\sqrt{q_g}}\right)>0,
 \quad s_i/\sigma_g=1+O(1/T),\qquad
 |\mathbb E E_i E_j|\le C'/T\quad(i\ne j,\ i,j\in g).
 \tag{4}
$$
最后一式用 $R_{ij}-a_i a_j=O(\sigma_g^2/T)$。每组的全部 $E_i$ 联合独立于本组的 $X_g$，可以彼此相关。

还需反向分解 $X_g=a_i Z_i+s_i W_i$，每对 $(Z_i,W_i)$ 内部是两个独立标准正态。未截断的组另取独立标准正态作 $W_i$。不同组的两对之间满足
$$
 T|\mathbb E Z_i Z_j|\le C,\qquad
 \max_{g(i)\ne g(j)}\left(\sqrt T|\mathbb E W_i Z_j|+|\mathbb E W_i W_j|\right)=o(1).
 \tag{5}
$$
确实 $|\mathbb E X_g Z_j|\le C'/(T\sqrt{q_g})$，$|\mathbb E X_g X_f|\le C'/(T\sqrt{q_g q_f})$ 对不同的截断组成立。代回 $W_i$ 后两项分别至多为 $C'/(\sigma_g\sqrt{L_g})$ 及 $C'/(\sigma_g\sqrt{L_g}\sigma_f\sqrt{L_f})$。没有将各组的正交补当作互相独立。

未截断的组满足
$$
 (\sqrt{2L_g}-\sqrt{2q_gT})/\sigma_g\to+\infty
 \tag{6}
$$
且一致。若 $q_g T<L_g/4$，直接成立。若 $n_g<T$，则 $L_g-q_gT=\sigma_g^2T-\log n_g\ge \sigma_g^2 T/2$ 最终成立，因 $\sigma_g^2T\gg(\log T)^4$。有理化根式之差即得 (6)。
