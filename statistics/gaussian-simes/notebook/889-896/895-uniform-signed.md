# 895　不随项数、权重或水平变化的显式谱半径

2026-12-15。解析证明草稿，待独立复核。一般双侧高斯 Simes 猜想尚未解决。本文只处理统一的弱相关范围，半径极小。没有对文献首创性作出判断。

## 1　命题

取任意有限 $m$，$Z\sim N_m(0,R)$，其中 $R$ 为相关矩阵。令 $p_i=2\Phi(-|Z_i|)$。对所有 $w_i>0$、$\sum_i w_i=1$、$0<\alpha<1$，记
$$
 F_R(\alpha,w)=\Pr\{\exists S\ne\varnothing,\ \forall i\in S,\
                   p_i\le\alpha\sum_{j\in S}w_j\}.
$$
则有以下充分条件，
$$
 \boxed{\qquad
 \|R-I\|_{\rm op}\le 2^{-615}
 \quad\Longrightarrow\quad
 F_R(\alpha,w)\le\alpha .
 \qquad} \tag{1}
$$
此处 $\|\cdot\|_{\rm op}$ 是 Euclidean 算子范数，左端等于 $R$ 的各特征值与 1 的最大绝对差，保留相关符号。在此范围内当且仅当 $R=I$ 取等号。等权时拒绝事件正是存在 $k$ 使 $p_{(k)}\le k\alpha/m$。

更具体地，置
$$
 \delta=1-\alpha,\qquad t_i=\alpha w_i,\qquad
 d=\left(\delta^2+\sum_i t_i^2\right)^{1/2},\quad y_i=t_i/d ,
$$
由 [893](893-cycle-scale.md) 对全表取 $l_i=\max(a,y_i)$。在 (1) 的范数条件下，
$$
 \boxed{\quad
 \alpha-F_R(\alpha,w)
 \ \ge\ 2^{-194}(1-\alpha)
     \sum_{i\ne j} R_{ij}^2 y_i y_j(l_i l_j)^{1/32}.
 \quad} \tag{2}
$$
下界也可用 $l_i\ge y_i$ 简化为 $2^{-194}(1-\alpha)\sum_{i\ne j}R_{ij}^2(y_i y_j)^{33/32}$。

## 2　证明

按权重从大到小同时重排检验和相关矩阵。记右端和式为 $Q$，$\epsilon=\|R-I\|_{\rm op}$。构造 $m$ 个星形模型。以 $h$ 为中心时只保留 $R_{hj},R_{jh}$ 中 $j<h$ 的非对角元，其余非对角元均设为零。仍检验所有原项，令拒绝率为 $F_h$。这里排序是为使用 894 的带符号余项估计。单独的星形下界允许任意中心权重。

因为 $\sum_{j<h}R_{hj}^2\le\epsilon^2$，每个星形模型均正定，并且满足 [893 式 (5)](893-cycle-scale.md)。各星形使用同一个全表尺度。每个无序对仅由一个星形计入，故
$$
 \sum_h(\alpha-F_h)\ge 2^{-193}\delta Q .
$$
由 [894 式 (1)](894-common-scale.md)，因 $2^{140}\epsilon\le1/2$，
$$
 \left|\alpha-F_R(\alpha,w)-\sum_h(\alpha-F_h)\right|
 \le2^{421}\delta\,\epsilon Q
 \le2^{-194}\delta Q .
$$
相减得 (2)。若有任一非零相关则 $Q>0$。独立等号见 [39](../001-050/39-independent.md)。

## 3　证明依赖及边界

- 星形下界由 [889](889-three-colors.md) 至 [893](893-cycle-scale.md) 得到。先将两个嵌套门槛写成三色划分。大偏移事件用指定标号入选的联合矩控制。再用一种颜色的环选出共同尺度。
- 余项上界由 [882](../882-888/882-signed-series.md) 至 [884](../882-888/884-log-spectrum.md) 的带符号行列式级数、[885](../882-888/885-hit-times.md) 至 [886](../882-888/886-averaged-projection.md) 的随机映射与投影、以及 [894](894-common-scale.md) 的尺度比较得到。为了得到常数半径，需要这些估计都使用同一对权重因子。
- [106](../101-141/106-uniform-all-levels.md) 在等权情形已有不依赖维数和水平的存在性草稿。[887](../882-888/887-uniform-error.md) 给出任意权重的显式半径，仍随维数收紧。本文把量词扩至全部权重、全部维数和全部水平共用一个明确的正数。较早的判据在许多具体输入上数值更宽。

完全相同或翻号的检验可以合并，合并时把权重相加。若集合中已选了同组的一项，就可把该组全部加入而保持成功，反向展开也保持成功。因此可以在合并后的相关矩阵上检验 (1)。这覆盖部分奇异原表。对合并后仍奇异或谱范数超出条件的一般模型，上面的证明没有给出结论。
