# 833　整个三元组的条件份额也可以超出质量

2026-12-15。解析证明草稿，待独立复核。这是对 [831 第 2 节](../825-832/831-fixed-blocks.md) 中**去掉弱相关条件**后的加强命题的反例。它不反驳 Simes 猜想。[834](834-outside-data.md) 将门槛实现为外部独立均匀项的数据，并证明同一模型的无条件 Simes 不等式严格成立。

## 1　接近重合的两项

取 [79](../051-100/79-boundary-shares.md) 的独立标准正态 $X,Y$。写
$$
 Z_1=X,\qquad Z_2=\epsilon X+\sqrt{1-\epsilon^2}Y,\qquad
 Z_3=-\epsilon X+\sqrt{1-\epsilon^2}Y,\qquad \epsilon\downarrow0.
$$
组内等质量 $a$。给定外部数据后，若强制本组三项中的任意一项、任意两项和全部三项，连同能带动的外部项，最大质量分别为
$$
 u=G(b),\qquad v=G(y),\qquad h=G(z),\qquad b>y>z>0,
$$
这里的强制指用相应质量对组外计算 [818](../818-824/818-pooled-triples.md) 的 $Q$，不让组内其余项参与。写
$$
 G(t)=2\bar\Phi(t),\qquad g(t)=2\phi(t),\qquad
 \lambda(t)=g(t)/G(t).
$$
记条件份额余量 $D=3-\sum_{i=1}^3\mathbb E H_i/a$。证明
$$
 \boxed{\quad
 \frac{D}{\epsilon g(z)}
 \ \longrightarrow\
 3\lambda(z)+2\lambda(y)(e^{z^2/2}-1)-\lambda(b).
 \quad} \tag{1}
$$
因此，固定任意 $z,y$ 后，若 $b$ 足够大，右侧严格为负。要得到这个结论，先固定门槛，再取 $\epsilon$ 足够小。

## 2　逐事件计算

对 $t=z,y$ 定义
$$
 P_t(X)=G((t+\epsilon |X|)/\sqrt{1-\epsilon^2}).
$$
若 $\epsilon|X|<\min(z,(y-z)/2,(b-y)/2)$，则两项 $Z_2,Z_3$ 同时在绝对值上达到 $t$ 的条件概率恰为 $P_t(X)$。这是因为 $||\sqrt{1-\epsilon^2}Y|-\epsilon |X||\ge t$ 只能取正向的分支。又 $||Z_2|-|Z_3||\le2\epsilon |X|$。所以若成功集只含其中一项，就总能把另一项也加进来，所需门槛从 $b$ 降到 $y$ 或从 $y$ 降到 $z$。这里加入外部项后使用对应的最大质量。故最大集中两项同时出现或同时缺席。上述对 $X$ 的限制失败的概率为 $O(e^{-c/\epsilon^2})$，$c>0$ 只依赖固定门槛。

于是本组总期望份额除以 $a$ 等于
$$
 \frac3h\mathbb E[\mathbf1_{\{|X|\ge z\}}P_z(X)]
 +\frac2v\mathbb E[\mathbf1_{\{|X|<z\}}P_y(X)]
 +\frac1u\mathbb E[\mathbf1_{\{|X|\ge b\}}(1-P_z(X))]
 +O(e^{-c/\epsilon^2}).
$$
依次对应全部选入、只选入接近重合的两项、只选入第一项。只有外部入选时本组份额为零。即使外部项单独已经能成功，只要组内有入选项，按组内入选项数计算的总质量仍是相应的 $Q$，由最大成功集的并集性质可知。

对固定 $t$ 有 $P_t(X)=G(t)-\epsilon g(t)|X|+O_{L^1}(\epsilon^2)$，由 $G',G''$ 有界及二阶矩有限。用 $\mathbb E[|X|\mathbf1_{\{|X|\ge t\}}]=g(t)$，上式常数项为 $3h+2(1-h)+1-h=3$，一次项取反后为
$$
 3g(z)^2/h+2g(y)(g(0)-g(z))/v-g(z)g(b)/u.
$$
除以 $g(z)$ 即得 (1)。此时合计了组内所有起点、所有配置及两个自由变量。负号与 [817](../805-817/817-unequal-triangle.md) 里单个有向分组的负号不同。

## 3　正定化

对固定的足够小 $\epsilon>0$，严格负号在把三元相关阵 $R$ 换成 $(1-\xi)R+\xi I$，$0<\xi\ll1$ 时仍成立。用独立标准高斯噪声作耦合，变量几乎处处收敛，有限门槛发生平局的概率为零。给定固定外部数据，归一化份额有常数上界，故可用支配收敛。这样得到正定三元组。
