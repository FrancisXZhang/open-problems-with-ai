# 412　把所有组间相关压缩到少量高斯投影

2026-12-14。解析证明草稿，待独立复核。[406](406-block-transition.md) 在 $v\to0$ 时给出极限公式。以下不作此假定，目标是把同一矩阵类的误报率写成低维高斯积分。第 [414](414-block-formula.md) 篇给出公式。

## 1　谱截断

写 $Z_i=\langle u_i,Y_0\rangle$，$Y_0$ 是标准高斯，$u_i$ 是单位向量。取
$$
 x_i=\sqrt T u_i,\qquad A=\frac1m\sum_i x_i x_i^\top,\qquad
 r=\lfloor\log T\rfloor .
$$
令 $P$ 投影到 $A$ 的前 $r$ 个特征向量，维数不足时用全空间，并列特征值可任取正交基。这些非零特征方向对应 $R$ 的前几个特征向量。设 $C_0=\max(1,C)$，$C$ 取自 406 式 (1)。则
$$
 \begin{aligned}
 \frac1{m^2}\sum_{i,j}
 \big(TR_{ij}-\langle Px_i,Px_j\rangle\big)^2&\to0,\\
 \frac1m\#\{i:\|Px_i\|>2\sqrt{C_0}\}&\le e^{-c(\log T)^2}
 \end{aligned}\tag{1}
$$
对充分大的 $T$ 和一个 $c>0$ 成立。第一行只需 $r\to\infty$。这里用到的不仅是 $\operatorname{tr}(A^2)$ 有界。

## 2　投影后的高次矩

设 $X,X'$ 独立均匀地从 $x_i$ 中抽取。对任意正交投影 $Q$，偶次矩满足
$$
 \mathbb E\langle QX,QX'\rangle^{2k}
 =\|\mathbb E(QX)^{\otimes 2k}\|^2
 \le \|\mathbb E X^{\otimes 2k}\|^2
 \le C_0^{2k}+T^{2k}e^{-\min_g L_g} .\tag{2}
$$
第一步把内积逐因子展开。中间用 $Q^{\otimes 2k}$ 仍是正交投影。最后用同组有序对比例 $\sum_g\beta_g^2\le e^{-\min_g L_g}$，其余有序对用 406 式 (1)。该不等式与 [376 式 (3)](../370-376/376-spectral-remainder.md) 的逐项乘积论证等价。

取 $Q=P$，$k=\lfloor(\log T)^2\rfloor$，则 (2) 右侧至多 $2 C_0^{2k}$。在投影空间的单位球面选取欧氏距离 $1/4$ 的网，点数至多 $9^r$。取极大分离集后，半径 $1/8$ 的球内部不交且都在半径 $9/8$ 的球内，体积比较即得。把超出 $2\sqrt{C_0}$ 的投影按其单位方向分到最近网点，设各份质量为 $a_j$。同份中两方向距离至多 $1/2$，故内积至少 $7/8$，原投影内积大于 $3 C_0$。于是
$$
 9^{-r}(\sum_j a_j)^2\le\sum_j a_j^2\le2\cdot 3^{-2k}.
$$
这就给出 (1) 第二行。投影空间为零时无此类点。

## 3　剩余平方和为什么趋零

取 $Q=I-P$，$D=QAQ$，$b=\operatorname{tr}(D^2)$。这就是 (1) 第一行的左侧。由 (2) 取 $k=1$，$\operatorname{tr}(A^2)$ 有界，故 $\|D\|_{\rm op}\to0$。为排除大量小特征值仍留下正的平方和，固定任意整数 $k\ge2$，考虑 $2k$ 个位置的全部 $N=(2k-1)!!$ 种配对。

每个配对 $\pi$ 定义张量 $S_\pi$，其坐标 $(i_1,\ldots,i_{2k})$ 处的值为 $\prod_{\{a,b'\}\in\pi}D_{i_a i_{b'}}$，令 $S=\sum_\pi S_\pi$。直接收缩各对得
$$
 \langle S,\mathbb E(QX)^{\otimes 2k}\rangle
 =N\,\mathbb E(X^\top D X)^k\ge N b^k .
$$
因为 $\mathbb E X^\top D X=\operatorname{tr}(DA)=b$。另一方面，把两个配对连起来，每个长度为 $2j$ 的交替圈给内积中的因子 $\operatorname{tr}(D^{2j})$。两个配对完全相同给 $b^k$，不同则至少有一个 $j\ge2$，其因子至多 $\|D\|_{\rm op}^{2j-2} b=o(1)$。其余因子均有界。因此
$$
 \|S\|^2=N b^k+o(1).
$$
这里先固定 $k$。沿任何 $b\to b_*>0$ 的子列，Cauchy 不等式及 (2) 给
$N b_*^k\le C_0^{2k}$。这对所有固定 $k$ 都成立，然而 $N^{1/k}\to\infty$，矛盾。故 (1) 第一行成立。

## 4　去掉少数整组

记坏组为上述超界下标比例大于 $T^{-2}$ 的组。坏组的总质量至多 $T^2 e^{-c(\log T)^2}$。在其余各组中删去个别超界下标。对保留的下标记 $b_i=Px_i$，舍去的下标置 $b_i=0$。其余证明中仍保留全部检验的原始权重。因 $\|Px_i\|\le\sqrt T$，置零后 (1) 第一行依然成立。也可只将超界下标置零，后面统一使用本节的规则。

对第 406 篇反向分解中的 $W_i$，在底层空间中把其单位向量记为 $w_i$。未截断组的辅助变量可选在独立新坐标上。需截断的非坏组中，把 $X_g$ 对应的向量记作 $u_g^*$。由组平均的表达式，
$$
 \|Pu_g^*\|\le
 \frac{2\sqrt{C_0}/\sqrt T+T^{-2}}{\sqrt{\operatorname{Var}(\bar Z_g)}}
 \le C'/\sqrt{L_g}.
$$
于是对所有保留下标，$\|Pw_i\|\le C'/(\sigma_g\sqrt{L_g})=o(1)$，这里用了 $w_i=(u_g^*-a_i u_i)/s_i$。该控制允许在固定少量主成分后继续计算组截断概率。
