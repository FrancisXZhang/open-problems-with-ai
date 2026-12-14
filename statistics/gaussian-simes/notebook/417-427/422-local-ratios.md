# 422　极小 p 值的内部比例和条件泊松模型

2026-12-14。解析推导，待独立复核。沿用 [420](420-terminal-intensity.md)、[421](421-local-generating.md)。给定 $Y$，下面构造有限个独立齐次泊松过程。每个源点会生成一批位置成固定比例的点。先取固定 $K$，再按 421 的次序取极限。

## 1　由相关矩阵和 $Y$ 定义比例

令 $D_K=\lceil e^{8K}\rceil$。若 $|B_i(4K)|>D_K$，令 $J_{is}=\varnothing$。其余中心 $i$ 对每个 $k\in B_i(4K)$ 将 $Y_k$ 乘以 $R_{ik}$ 的符号，记为 $\widetilde Y_k$，同理定义 $\widetilde X_k,\widetilde Z_k$。在固定 $K$ 下最终 $r_{ik}>1/2$。取 $s=\pm1$，
$$
 q_{ik}^s=\exp\left(-2\lambda_{ik}
       +s\sqrt{2T}(\widetilde Y_k-r_{ik}Y_i)\right).
$$
特别地 $q_{ii}^s=1$。对 $j\in B_i(K)$，当且仅当 $i$ 在所有 $k\in B_j(K)$ 中使 $q_{ik}^s$ 最大，平局时下标最小，才把 $j$ 放入 $J_{is}$。三角不等式保证所用 $k$ 全在 $B_i(4K)$ 中。每个保留的 $q_{ij}^s$ 在 $(0,1]$ 中。定义中没有额外要求 $i$ 本身一定入选。

对每个 $(i,s)$，在 $(0,\infty)$ 上放独立齐次泊松过程，条件速率为 $l_{is}$。每个源点 $x$ 生成
$$
 \{x/q_{ij}^s:j\in J_{is}\}\quad\text{按重数计入}.\tag{1}
$$
记一批生成点在 421 小格中的计数向量为 $\mathbf c_{is}(x)$。全体生成点的条件概率生成函数为
$$
 \exp\left(\sum_{i,s} l_{is}\int_0^u
     (\mathbf z^{\mathbf c_{is}(x)}-1)\,dx\right).\tag{2}
$$
这是把源点数按泊松概率求和得到的。

## 2　固定中心位置后的比较

给定 $Y$ 时，$x_i\in dx$ 且 $Z_i$ 符号为 $s$ 的密度是 $g_i^s(x)/(2m)$，其中 $g_i^s(x)$ 将 420 中的 $z_0$ 换成 $z_x=z(T-\log x)$。于是
$$
 \sum_{i,s}\int_0^u\mathbb E\left|\frac{g_i^s(x)}{2m}-l_{is}\right|\,dx=o(1).\tag{3}
$$
确实两项在 $Y_i$ 上加权后分别是均值 $s b z_x,s b z_0$，方差都为 $\sigma^2$ 的正态。对 $\epsilon\le x\le u$，均值之差除以标准差为 $O_{\epsilon,u}(1/\sqrt\ell)$，故密度差积分趋零。在 $x<\epsilon$ 用总量 $2\epsilon$。

固定 $x_i=x$ 及符号 $s$ 后，可用条件正态分布生成其余坐标，
$$
 s\widetilde Z_k=r_{ik} z_x+
 s b(\widetilde Y_k-r_{ik}Y_i)+s\sigma(\widetilde X_k-r_{ik}X_i),
$$
其中最后的残差阵独立于 $X_i,Y$。在 (3) 替换后的 $g_i^s$ 加权分布下，$Y$ 的各残差联合分布也保持不变，独立于 $Y_i$。对 $\epsilon\le x\le u$ 和 $k\in B_i(4K)$，
$$
 \log(x_i/x_k)=\log q_{ik}^s+o_{\Pr}(1) .\tag{4}
$$
此处实际 $x_k$ 仍用固定 $z_x$ 生成。由于残差标准差 $\sqrt{1-r_{ik}^2}=O_K(T^{-1/2})$，有 $s\widetilde Z_k=z_x+O_{\Pr,K}(T^{-1/2})$。用 $-(\log G)'(z)=z+O(1/z)$ 展开，得主项 $z_x(s\widetilde Z_k-z_x)$。由 $z_x/\sqrt{2T}\to1$、$b\to1$、$\sigma\to0$ 得 (4)。所有概率误差对上述区间和单对一致。

比较几乎相等的两点还要单独检查次序。中心能否得到 $j$ 只需比较 $i$ 与每个 $k$。对 $r_{ik}<1$，将 $s\widetilde Z_k-z_x$ 除以 $\sqrt{1-r_{ik}^2}$，判别门槛是
$$
 z_x(1-r_{ik})/\sqrt{1-r_{ik}^2}.
$$
将 $z_x$ 换成 $\sqrt{2T}$ 的误差一致趋零。随机一侧由 $bN+\sigma N'$ 换为 $N$，其中两者的输入是独立标准正态。用标准正态密度有界及 $L^2$ 误差趋零，次序判断失误概率趋零。反号尾的概率也趋零。$r_{ik}=1$ 时原点和近似点均严格同值，保持相同的下标规则。

对保留中心只需固定至多 $D_K$ 个比较。格子边界的误差也在 $x$ 上积分后消失，因为按 $g_i^s$ 加权后 $q$ 的分布不依赖 $x$，而 $x/q$ 离一个固定正端点的对数距离小于 $\eta$ 的 $x\in(0,u]$ 总长度为 $O_u(\eta)$。先限制 $x\ge\epsilon$，再让 $\epsilon\downarrow0$。因此在真中心活跃并保留的条件积分中，可同时换掉归属和各格计数。任意一致有界的附加因子如 $\mathbf1_D(Y)$ 均可保留。对固定 $K$ 也可乘每批点数或其平方，因为它们至多为 $D_K,D_K^2$。

## 3　从条件函数到事件概率

被舍弃中心活跃的概率至多 $u M e^{4K}/D_K$，由 421 式 (1) 得出。分给这些中心的点数之和的期望为 $o_*(1)$，用 $N$ 的二阶矩和 Cauchy 不等式。故 421 式 (4) 可在 $L^1$ 中换成 (2) 的指数，误差 $o_*(1)$。结合 421 式 (3)，真计数与 (1) 的计数对任何固定格子事件的条件概率之差为 $o_{*,L^1}(1)$。

最后一步可如下验证。在 $\mathbb N_0^d$ 的一点紧化上，所有分量严格介于 0 和 1 的单项式 $\mathbf n\mapsto\mathbf z^{\mathbf n}$ 在无穷远取 0。它们与常数生成分点的代数，故由 Stone–Weierstrass 定理可一致逼近任一有限集的指示函数。两种总点数的无条件均值都一致有界，真点为 $u$，生成点由下节估计。截断总数再逼近有限集即可。

## 4　保留平均强度和二阶控制

定义
$$
 \Lambda=\sum_{i,s} l_{is}\sum_{j\in J_{is}} q_{ij}^s,\qquad
 B=\sum_{i,s} l_{is}\sum_{j,k\in J_{is}}\min(q_{ij}^s,q_{ik}^s).
$$
则
$$
 \mathbb E|\Lambda-\Lambda^0|=o_*(1),\qquad
 \sup_{K\ge1}\limsup_{m\to\infty}\mathbb E B<\infty .\tag{5}
$$
在 $(0,1]$ 中单批点数及其平方对源位置积分，分别给出两条和式中的内和。对真分配，保留中心所得点数的条件均值与 $\mathbb E_Y N$ 相差 $o_{*,L^1}(1)$，且由 (3) 后者与 $\Lambda^0$ 相差 $o_{L^1}(1)$。各中心点数的平方和不超过 $N^2$。第 2 节对每个固定 $K$ 的比较证明 (5)，其中二阶只需保留中心的单侧上界。

此后略去空批。每个非空批以 $q_*=\max_j q_j$ 归一化，将 $q_j$ 同除以 $q_*$，其速率改成 $l_{is}q_*$，对应源位置 $x/q_*$。生成点、$\Lambda,B$ 均不改变。
