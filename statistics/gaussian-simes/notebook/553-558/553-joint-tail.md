# 553　在中心对称凸集内，同时收紧若干高斯投影的门槛

2026-12-14。解析证明草稿，待独立复核。本篇引理用于 [554](554-pruning.md) 的任意项数比较和 [555](555-three-charges.md) 的三项归约。未核定新颖性。

## 1　联合尾概率除以单个边际尾概率

令 $Y$ 为任意有限维标准高斯向量，$C$ 为关于原点对称的凸 Borel 集。记
$$
 X_i=\langle u_i,Y\rangle,\quad \|u_i\|=1,\qquad
 G(a)=2\bar\Phi(a),\quad z_q=G^{-1}(q),\quad p_i=G(|X_i|).
$$
$\Phi,\phi$ 是标准正态分布函数和密度。对非空有限下标集 $L$，令 $E_L(q)=\{p_i\le q\ (i\in L)\}$。任取 $0<r<q<1$，有
$$
 \boxed{\quad \frac{\Pr(C\cap E_L(r))}{r}
       \le \frac{\Pr(C\cap E_L(q))}{q}.\quad} \tag{1}
$$
事件 $C$ 可依赖全部投影。相关符号、秩、方向数均任意。$E_L$ 要求指定的每一项都越线。把交集换成并集一般就不成立，例如两项独立时并集概率除以 $q$ 是 $2-q$。

## 2　所用两个外部定理

* [Fathi、Gozlan、Prod’homme，定理 1](https://arxiv.org/pdf/1904.06053#page=1) 给出 Caffarelli 收缩定理。这里只用源为标准高斯、目标为同一高斯在有界凸集上的归一化限制。相对密度是常数乘凸集指示，允许势函数在集外取正无穷。
* [Ruilin Li 和 Luning Li，定理 4](https://www.math.toronto.edu/undergrad/projects-undergrad/Project05.pdf#page=17) 给出高斯等周不等式的邻域形式。标准高斯测度为 $v$ 的闭集，其半径 $h>0$ 的邻域测度至少为 $\Phi(\Phi^{-1}(v)+h)$。

## 3　证明及定量版本

若 $\Pr(C)=0$ 则显然。先把 $C$ 与以原点为中心的闭球相交，取半径充分大使概率为正，写 $\mu$ 为该限制下的条件分布。对凸集闭包与内部的差异可忽略，因为正测度凸集的边界零测。由收缩定理有一个 1-Lipschitz 映射将标准高斯推到 $\mu$。

对固定符号 $\epsilon_i\in\{-1,1\}$ 定义
$$
 A_\epsilon(t)=\{y:\epsilon_i\langle u_i,y\rangle\ge t\ (i\in L)\},\quad
 v_\epsilon(t)=\mu(A_\epsilon(t)).
$$
拉回到标准高斯空间，$A_\epsilon(t+h)$ 的原像的开 $h$ 邻域包含在 $A_\epsilon(t)$ 的原像中，因为各投影与收缩映射的复合均为 1-Lipschitz。原像为闭集，可先取任意小于 $h$ 的邻域半径再放大到 $h$。故
$$
 v_\epsilon(t+h)\le
 \bar\Phi\left(\bar\Phi^{-1}(v_\epsilon(t))+h\right). \tag{2}
$$
零概率处右侧取零。由对称性，$v_\epsilon(0)\le1/2$，只需看其中一项。令 $a=z_q,\ h=z_r-z_q$，先从零用 (2) 得 $v_\epsilon(a)\le\bar\Phi(a)$。若它非零，写 $d_\epsilon=\bar\Phi^{-1}(v_\epsilon(a))\ge a$，再次用 (2) 得
$$
 \frac{v_\epsilon(a+h)}{v_\epsilon(a)}
 \le \frac{\bar\Phi(d_\epsilon+h)}{\bar\Phi(d_\epsilon)}
 \le \frac{\bar\Phi(a+h)}{\bar\Phi(a)}=\frac rq .
$$
最后一步用正态风险率严格递增，其倒数为 $\int_0^\infty e^{-xt-t^2/2}\,dt$。求和时 $a>0$，不同符号事件不交。乘回限制集的概率并让闭球半径趋于无穷即得 (1)。式 (2) 也随此极限保留。

具体地，令 $\mu$ 改指只条件于原来的 $C$，用这时的 $v_\epsilon,d_\epsilon$ 定义
$$
 D(L,C;q,r)=\frac{\Pr(C\cap E_L(q))}{q}
           -\frac{\Pr(C\cap E_L(r))}{r}.
$$
有
$$
 D(L,C;q,r)\ge\frac{\Pr(C)}q\sum_{\epsilon:v_\epsilon(a)>0}
  v_\epsilon(a)\left[1-\frac qr\,
   \frac{\bar\Phi(d_\epsilon+h)}{\bar\Phi(d_\epsilon)}\right]\ge0. \tag{3}
$$
只要有一种符号使 $0<v_\epsilon(a)<q/2$，这个余量即严格为正。特别地，$L$ 中有两个不共线方向且 $\Pr(C\cap E_L(q))>0$ 就足够。此时每种符号在零处都严格小于 $1/2$，因为 $C$ 含原点的一个开邻域，两方向在其中存在符号不符而第一项符号符合的开集。

## 4　一个无条件的推论

权重 $w_i>0$ 合计 1，$w(S)=\sum_{i\in S}w_i$。先取 $S_0=\{i:p_i\le\alpha\}$。对任意中心对称凸集 $C$ 有
$$
 \Pr\big(C,\ S_0\ne\varnothing,\ \max_{i\in S_0} p_i\le\alpha w(S_0)\big)
 \le E[\mathbf1_C w(S_0)]\le\alpha\Pr(C).
$$
固定 $S_0=S\ne\varnothing$，把 $\{p_i>\alpha:i\notin S\}$ 与 $C$ 相交仍是中心对称凸集。对 $L=S$ 使用 (1) 后按 $S$ 求和，得到第一步。第二步对各个单项用 (1) 并让较大的门槛趋于 1。这覆盖了等权 Simes 的最后两档，因为只有一项未过 $\alpha$ 时，倒数第二档要求剩下所有项都越线。还包括更早档次中恰好全体初选项一起达标的情形。一般拒绝还可能由初选集的真子集触发。
