# 720　高斯投影同时缩放时的导数界与降一维的代价

2026-12-15。解析证明草稿待独立复核。固定任意正有限参数 $a_1,\ldots,a_n,c$，$A=\sum a_i$，$H=A+c$。不同单位直线 $u_i\in\mathbb R^r$，$Z_i=\langle u_i,Y\rangle$，$Y$ 为标准高斯。用 [714](../705-717/714-tie-derivative.md) 的 $U(p)$。令
$$
 Q(s)=\mathbb E U\big((G(s|Z_i|))_i\big),\qquad 0<s\le1,
 \qquad K_*=\sup_{0<y\le1} e^{H^2/2} y^{-3/2} e^{-c^2/(2y)}.
$$
此处 $s$ 缩放高斯投影，$G=2\bar\Phi$。$Q(1)$ 即原辅助比值。

## 1　控制所有前缀导数

存在绝对常数 $C$ 使
$$
 \boxed{\qquad 0<-s Q'(s)\le C A K_* .\qquad} \tag{1}
$$
与 $r,n$、最小权重和方向间隔均无关。特别地 [715 式 (4)](../705-717/715-correlation-matrix.md) 的 $\sum_i T_i$ 有上界 $C A K_*$，该上界无需方向最小性。

先固定互异的 p 值。设 $p\in(0,1)$，则
$$
 \sum_{j:p_j\ge p}U_j\le
 \frac{48K_*}{\sqrt p}\sum_i\frac{a_i}{p\vee p_i}. \tag{2}
$$
事实上把所有 $p_j\ge p$ 的阈值同时降低 $h$，充分小的 $h$ 不改变次序。按 [644](../636-649/644-insertion-mass.md) 的单调到达过程表示接受条件，在通过事件上因此损失的样本必有 $m(p)\le h$。因为被降低的某个前缀在原位置的余量至多为 $h$，而 $m(p)$ 不超过该余量。权重 $k_c(y)$ 不因这一比较改变，至多为 $K_*$。由 [654 式 (1)](../653-670/654-conditional-boundary.md) 第二界除以 $h$ 并取极限，即得 (2)。在这里 $p$ 可以恰好等于某一阈值。

现在 $p_i=G(s|Z_i|)$，有 $p_i\ge G(|Z_i|)$，后一项均匀。因此
$$
 \mathbb E\sum_{j:p_j\ge p}U_j
 \le 48 A K_* p^{-1/2}\big(1+\log(1/p)\big).
$$
对固定有限表可用 [714](../705-717/714-tie-derivative.md) 的有界一阶导数和投影一阶矩在期望下求导。写 $x_j=s|Z_j|$，则
$$
 -sQ'(s)=\mathbb E\sum_j x_j g(x_j)U_j,\qquad
 x_j g(x_j)\le C_0 p_j(1+\log(1/p_j)).
$$
最后一步由 $g(x)/G(x)\le1+x$ 和 $G(x)\le e^{-x^2/2}$。在 $2^{-k-1}\le p_j<2^{-k}$ 上应用上一界，最后只需对 $\sum_{k\ge0}2^{-k/2}(1+k)^2$ 求和。正性来自 [714 式 (1)](../705-717/714-tie-derivative.md)。这就证明 (1)。

## 2　随机降一维

对 $r\ge2$ 取独立均匀的单位向量 $e$。把每个 $u_i$ 投影到 $e^\perp$ 后标准化，得到 $r-1$ 维单位方向，几乎必然有定义。相同直线可合并。记其辅助比值为 $Q_e$，另记
$$
 q_e=\mathbb E_Y U\big((G(|\langle u_i,(I-ee^\top)Y\rangle|))_i\big).
$$
前者的绝对投影更大，故 $Q_e\le q_e$。有
$$
 \boxed{\quad
 \mathbb E_e Q_e\le\mathbb E_e q_e
 \le Q(1)+ C A K_* /(r-1).
 \quad} \tag{3}
$$
事实上 $(I-ee^\top)Y$ 的边际分布旋转不变，长度服从 $\chi_{r-1}$。它与 $B Y$ 同分布，其中 $B$ 独立于 $Y$，$B^2$ 服从参数 $((r-1)/2,1/2)$ 的 Beta 分布。这可由标准高斯的半径独立于方向、前 $r-1$ 个坐标平方和占全部平方和的比例直接得到。于是
$$
 \mathbb E_e q_e-Q(1)=\mathbb E[Q(B)-Q(1)]
 \le C A K_*\,\mathbb E[-\log B].
$$
记 $d=(r-1)/2$，$B^2$ 的密度相对于 $\operatorname{Beta}(d,1)$ 的密度比正比于 $(1-x)^{-1/2}$，随 $x$ 增大。故对递减函数 $-\log x$ 的期望不超过后者的 $1/d$，也可将两份独立样本上的反向单调差相乘验证。因此 $\mathbb E[-\log B]\le1/(r-1)$。

## 3　秩变化的一阶误差

直接对随机的 $s=B$ 作一次积分还能得到，不需要二阶导数，
$$
 \mathbb E_e q_e-Q(1)
 =\int_0^1 \Pr(B\le s)\,[-Q'(s)]\,ds .
$$
(3) 给出未标准化投影的上界。标准化带来的额外下降尚未与上式右边精确比较。一个可能直接排除最小失败维数的充分条件是
$\mathbb E_e(q_e-Q_e)\ge\mathbb E_e q_e-Q(1)$，但本篇没有证明这一条件。
