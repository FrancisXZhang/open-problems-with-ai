# 413　保留组间共同因素后的依概率近似

2026-12-14。局部解析证明草稿，待独立复核。接 [412](412-spectral-truncation.md)。用 $Y$ 表示 $Y_0$ 在投影空间的标准正态坐标，$b_i$ 也以同一基写出。所有原始检验仍由 $Y_0$ 生成。令
$$
 \begin{aligned}
 \ell_i(t,Y)&=\exp(-t\|b_i\|^2/T)
       \cosh\!\left(\sqrt{2t/T}\,\langle b_i,Y\rangle\right),\\
 a_g(t)&=\Phi\left((\sqrt{2L_g}-\sqrt{2q_gt})/\sigma_g\right),\\
 A_t(Y)&=\frac1m\sum_i a_{g(i)}(t)\ell_i(t,Y).
 \end{aligned}\tag{1}
$$
本篇 $a_g(t)$ 为组系数，区别于 406 中固定的单项载荷。$A_t$ 是连续非负偶凸函数，$\mathbb E A_t\le1$。目标是在 $[0,V]$ 近似全程最大值，并在最小的若干 p 值处近似单项条件概率。两种近似的结论不同。

## 1　单项权重的误差

对 $0\le t\le T+O(1)$，第 407 篇的 $p_i(t)$ 满足
$$
 \max_i |p_i(t)-a_{g(i)}(t)|=o(1)
 \quad\text{一致成立}.\tag{2}
$$
未截断组用 406 式 (6)，把 $T$ 增加有界量不影响结论。需截断组且 $t\ge L_g/16$ 时，沿用 407 式 (2) 的估计，把 $z(t+U)$ 换为 $\sqrt{2t}$ 后的平均误差至多 $C'\log T/\sqrt{L_g}$，再除以 $s_i$ 仍趋零。载荷误差按 406 式 (4) 估计。当 $t<L_g/16$，由单调性两者均夹在各自于 $L_g/16$ 的值与 1 之间，故也成立。

## 2　条件于投影后的单项积分

对第 412 篇保留的每一个下标，一致有
$$
 \left\|\mathbb E[D_i(t)\mid Y]-p_i(t)\ell_i(t,Y)\right\|_2=o(1),
 \qquad 0\le t\le T+O(1).\tag{3}
$$
这里没有对单项 $D_i(t)$ 本身要求有界二阶矩。先说明 408 第 2 节的一个推论。若两对标准正态满足 406 式 (5)，各自内部独立，分别按自身的区间和门槛截断，第一坐标之间的相关为 $\rho$，则同一时刻
$$
 \mathbb E[D_i(t)D_j(t)]
 =p_i(t)p_j(t)\cosh(2t\rho)+o(1).\tag{4}
$$
确实在 [408](408-pair-path.md) 的密度比积分中，把核换成 $\exp(2t\rho\,\varepsilon\varepsilon')$。在 $U,U',|y|,|y'|$ 有界时误差一致趋零，因
$z(t+U)z(t+U')=2t+O(\log(2+T)+U+U')$
且 $T|\rho|$ 有界。余下用 408 式 (2) 的可积界，固定截断后再放大积分区域。该界在 $t\le T+O(1)$ 仍成立。对符号平均即得 (4)。

给定 $Y$，对同一项取两份条件独立副本，分别用独立的正交补标准正态。这两对的第一坐标相关为 $\|b_i\|^2/T$，跨副本的另外两个类型的相关绝对值至多 $\|b_i\|\|Pw_i\|/\sqrt T$ 和 $\|Pw_i\|^2$。故可用 (4)，得
$$
 \mathbb E\{(\mathbb E[D_i(t)\mid Y])^2\}
 =p_i(t)^2\cosh(2t\|b_i\|^2/T)+o(1).
$$
而 $\mathbb E\ell_i^2=\cosh(2t\|b_i\|^2/T)$。计算交叉项 $\mathbb E[D_i(t)\ell_i(t,Y)]$ 时，把 $\cosh$ 分成两个指数，这等于把底层高斯分别平移 $\pm\sqrt{2t/T}\,b_i$ 后的期望平均。于是 $(Z_i,W_i)$ 两个均值分别平移
$$
 \pm\sqrt{2t}\|b_i\|^2/T,\qquad
 \pm\sqrt{2t/T}\,\langle Pw_i,b_i\rangle.
$$
第二个平移量一致为 $o(1)$。用乘积边际下 $Z_i=\varepsilon z(t+U), W_i=\varepsilon y$ 的积分，将均值平移的密度比换成 $\exp(\pm\varepsilon\,2t\|b_i\|^2/T)$，误差为 $o(1)$。理由同 (4)，平移的平方和为 $o(1)$，密度比至多 $C'\exp(U/4+y^2/4)$。所以交叉项等于 $p_i(t)\cosh(2t\|b_i\|^2/T)+o(1)$，展开平方得到 (3)。

## 3　整组的单点二阶近似

在 $0\le t\le V$，一致有
$$
 \|D_t-A_t(Y)\|_2=o(1).\tag{5}
$$
先对 (3) 平均，并用 (2) 及 $\ell_i$ 的一致二阶矩上界。舍去的极少数下标对 $D_t$ 的贡献也在 $L^2$ 中趋零，因同组项总二阶矩由 407 式 (3) 及对角上界控制，其余对用 (4) 的常数上界。因此 $\|\mathbb E[D_t\mid Y]-A_t\|_2=o(1)$。

再由 (4)、(2) 和 407 同组估计，
$$
 \mathbb E D_t^2=
 m^{-2}\sum_{g(i)\ne g(j)} a_{g(i)}(t)a_{g(j)}(t)\cosh(2t R_{ij})+o(1).
$$
而 $\mathbb E A_t^2$ 是在全部有序对上把 $R_{ij}$ 换成 $\langle b_i,b_j\rangle/T$ 的同一个和，因正态矩母函数给出 $\mathbb E(\ell_i\ell_j)=\cosh(2t\langle b_i,b_j\rangle/T)$。后式的同组部分由组质量平方和趋零而消失。组间两个双曲余弦的自变量均有界，由第 412 篇的平方平均近似与 Cauchy 不等式，两个二阶矩之差为 $o(1)$。用条件期望的正交分解即得 (5)。

## 4　比较最大值

有
$$
 \sup_{0\le t\le V}|H_t-A_t(Y)|\to0
 \quad\text{依概率},\qquad
 \mathbb E|A_T-A_V|\to0 .\tag{6}
$$
为说明第一项中可把上确界放到误差之外，令
$$
 d_*(s,t)=d(s,t)+\sqrt{t/T}-\sqrt{s/T}
       +m^{-1}\sum_i(a_{g(i)}(s)-a_{g(i)}(t)),\quad s\le t.
$$
总长度有界。在 $\sqrt{t/T}$ 坐标中，$\ell_i$ 的一阶导数及其函数值的全程上确界均有一致二阶矩上界。这由 $\langle b_i,Y\rangle$ 的方差有界，指数乘一次多项式的高斯积分有限得到。故
$\|A_t-A_s\|_2\le C'd_*(s,t)$。
将 408 第 4 节的逐层比较用在 $D_t-A_t$ 上，以 $d_*$ 代替 $d$。结合 (5)，在间距不超过 $1/T$、点数 $O(T^2)$ 的等距网格上，最大绝对误差依概率趋零。

网格之间，$A_t$ 的最大振幅依概率趋零。确实每个 $a_g$ 的振幅至多 $C'/(\sigma_g\sqrt T)$，由导数上界乘 $\sqrt t$ 的增量得到。$\ell_i$ 用上述导数估计，先取各项振幅上界再平均。又 $e^{-t}D_t$ 非增，可由左右网格点同时夹逼，网格两端的 $D_t$ 最大值为 $O_{\Pr}(1)$，因为 $\mathbb E\sup_t A_t$ 有界。再用 407 式 (1) 恢复 $H_t$。末项 $\mathbb E|A_T-A_V|\to0$ 用同一导数界和 $\sqrt T-\sqrt V=O((\log T)/\sqrt T)$ 即可。
