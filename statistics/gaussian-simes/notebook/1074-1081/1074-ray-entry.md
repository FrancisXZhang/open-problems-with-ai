# 1074　固定全部组外数据后，沿一条射线控制正向入选位置

2026-12-15。解析证明草稿，待独立复核。[833](../833-836/833-conditional-obstruction.md) 表明，固定组外数据后，即使整组的条件份额也可能超过本组质量。下面给出一种保证每一项都满足条件界的充分条件。主要参数是组内相关与秩。组内和组外的项数任意有限，权重任意正。

## 1　固定组外数据

各项的质量 $h_j=\alpha w_j$，$\sum_j w_j=1$，$0<\alpha<1$。记 $h(J)=\sum_{j\in J}h_j$。当非空集合中的 p 值都不超过该集合的质量时，称它成功。成功集并起来仍成功。令 $S$ 为最大成功集，无成功集时取空集。写 $q=h(S)$，各项的份额是 $h_i\mathbf1_{\{i\in S\}}/q$，零分母的项取零。它们的和是拒绝事件的指标。等权时拒绝事件就是通常的 Simes 事件。

取一组 $B$，组外的 p 值完全固定，允许平局。组内 $Z$ 为联合高斯向量，边际标准正态，$p_j=G(|Z_j|)$，其中
$$
     G=2\bar\Phi,\qquad g=2\phi,\qquad \lambda=g/G .
$$
组外随机且与组内独立时可直接对这些固定配置积分。记
$$
 M=h(B),\qquad q_*=M+\max_{J\subseteq B^c}
 \{h(J):p_j\le M+h(J)\ (j\in J)\},\qquad a=G^{-1}(q_*).
$$
允许 $J$ 为空。把任一成功集的组内部分补成全组，只检验组外部分，知原来的质量至多 $q_*$。因此所有成功门槛在正态尺度上至少为 $a\ge G^{-1}(\alpha)>0$。若组内所有绝对值都至少为 $a$，则可用达到最大值的 $J$，实际质量恰为 $q_*$。

固定 $i\in B$，仅要求这一行满足
$$
        r_j=|\rho_{ij}|\ge c,\qquad 0<c<1,\quad j\in B .
$$
设本组秩至多 $n$，$n\ge2$。如 [1063](../1063-1073/1063-first-level.md) 调号后可用
$$
 x=|Z_i|,\quad Y_j(x,W)=r_j x+\langle v_j,W\rangle,\quad
 \|v_j\|=\sqrt{1-r_j^2}\le\sigma=\sqrt{1-c^2}.
$$
这里 $W$ 是独立于 $x$ 的 $n-1$ 维标准高斯向量，可补上不用的维数。由高斯正交分解，残差与 $Z_i$ 独立，整组残差同时乘以它的符号仍有原分布。特别地 $Y_i=x$。实际规则取 $|Y_j|$。以下固定 $W$。

## 2　两种入选规则

考察含 $i$ 的集合，要求其中每个组内成员的 $Y_j$ 都正向达到该集合的门槛，组外保留原条件。以 $Q(x,W)$ 表示这样的成功集合的最大质量，若无则为零。它随 $x$ 不减。记其首次非零点为 $X(W)$。候选集合有限，条件闭，且单项集 $\{i\}$ 总可在足够大的 $x$ 成功。故
$$
 a\le X\le G^{-1}(h_i),\qquad Q(X,W)\ge p=G(X),\qquad q(x,W)\ge Q(x,W).
$$
记 $R=\|W\|$。当 $x\ge y(R)=(a+\sigma R)/c$ 时全组正向达到 $a$，故 $Q(x,W)=q_*$。写
$$
 \begin{aligned}
 \Delta(W)&=1-\int_X^\infty \frac{g(x)}{Q(x,W)}\,dx,\\
 C(W)&=\int_{\{x<X,\ i\in S(x,W)\}}\frac{g(x)}{q(x,W)}\,dx .
 \end{aligned}
$$
把 $Q(x,W)$ 换为 $p$ 后第一个积分为 1。于是
$$
 H_i=\mathbb E\frac{\mathbf1_{\{i\in S\}}}{q}
 \le 1-\mathbb E\Delta+\mathbb E C . \tag{1}
$$
这里质量已经含有 $\alpha$。在 $\Delta$ 的非负差值积分中只取 $x\ge y(R)$。因 $(1/G)'=\lambda/G$ 递增，有
$$
 \Delta\ge G(y(R))(1/p-1/q_*)
         \ge (X-a)\lambda(a)\frac{G(y(R))}{G(a)} . \tag{2}
$$

当 $x<X$ 且 $i\in S$ 时，$x\ge a$，并且至少有一个组内成员反向达到 $-a$ 或更低。否则同一集合已经正向成功。由 $Y_j\ge cx-\sigma R$，得到
$$
 A=\frac{(1+c)a}{\sigma},\qquad R\ge A,\qquad x\le b(R)=\frac{\sigma R-a}{c}.
$$
对正数 $x$，有 $x<\lambda(x)<x+1/x$。第一式由 $\int_x^\infty t\phi(t)\,dt=\phi(x)$ 得到，第二式用分部积分及 $\int_x^\infty\phi(t)t^{-2}dt<\bar\Phi(x)/x^2$。因 $\lambda'=\lambda(\lambda-x)$，这也给出 $\lambda$ 递增且 $\lambda(x)/x$ 递减。再用 $q(x,W)\ge G(x)$ 对入选点成立，在 $R\ge A$ 时取 $z=\min(X,b(R))$，则
$$
 C\le\int_a^z\lambda(x)\,dx
 \le(z-a)\lambda(a)\frac{1+z/a}{2}
 \le (X-a)\lambda(a)\frac{1+b(R)/a}{2}. \tag{3}
$$
在 $R<A$ 时 $C=0$。这一步保留了反向过线对 $x$ 本身给出的上限。

## 3　缩放

关键是 $(X-a)$ 与 $R$ 有关，不能作为独立因子提出。固定 $0<\theta\le1$。有
$$
            X(\theta W)-a\ge \theta(X(W)-a). \tag{4}
$$
事实上，令 $x'=X(\theta W)$，$x=a+(x'-a)/\theta$。在 $(x',\theta W)$ 取得成功的任一正向集合，其门槛 $z$ 至少为 $a$，并且
$$
       z\le Y_j(x',\theta W)=(1-\theta)r_j a+\theta Y_j(x,W)
                        \quad(j\text{ 为集合内的组内成员}).
$$
由 $r_j a\le z$，可知 $Y_j(x,W)\ge z$。同一集合的组外条件没变，所以 $x\ge X(W)$。这证明了 (4)，并允许首次入选时最大集合发生跳跃。

## 4　只剩一个径向积分

对每个单位方向 $u$，函数 $f_u(R)=(X(Ru)-a)/R$ 在正半轴上非负、不增。令
$$
 L(R)=\frac{G(y(R))}{G(a)},\qquad
 U(R)=\mathbf1_{\{R\ge A\}}\frac{1+b(R)/a}{2}.
$$
$L-U$ 在 $A$ 左边为正，在右边为负。由 (2)、(3) 和标准高斯极坐标积分，对每个方向都可用
$$
 \begin{aligned}
 \int_0^\infty (\Delta(Ru)-C(Ru))R^{n-2}e^{-R^2/2}\,dR
 &\ge \lambda(a)\int_0^\infty f_u(R)(L(R)-U(R))R^{n-1}e^{-R^2/2}\,dR\\
 &\ge \lambda(a) f_u(A)\int_0^\infty (L(R)-U(R))R^{n-1}e^{-R^2/2}\,dR .
 \end{aligned}
$$
乘积在零点附近可积，因为 $X$ 有一致上界。因此若
$$
              \boxed{\quad \mathbb E L(T)>\mathbb E U(T),
                         \qquad T\sim\chi_n ,\quad} \tag{5}
$$
就有 $H_i\le1$。这里 $\chi_n$ 是 $n$ 维标准高斯向量的长度。额外的一次半径来自 (4)。

若组内秩大于 1，则对每一行都有某个 $r_j<1$。在 $W=0,\ x=a$，该项达不到 $a$。选入 $i$ 此时需要质量至少为 $q_*$，而漏掉任何组内项都会使质量严格小于 $q_*$，因为即使补满组内项也至多为 $q_*$。所以 $X>a$ 在原点的一个邻域内成立。对任一方向，若 $f_u(A)>0$ 则最后的下界严格为正，若为零则 $R>A$ 的部分为零而靠近零的积分严格为正。由 (1) 得 $H_i<1$。秩为 1 时全组 p 值相同且均匀，整组恰在该值不超过 $q_*$ 时入选，总质量此时为 $q_*$，故每行 $H_i=1$。
