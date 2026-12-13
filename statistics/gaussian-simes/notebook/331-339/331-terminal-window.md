# 331　在一段相邻的对数门槛内保留起点积分

2026-12-13。解析草稿，待独立复核。本篇对任意相关矩阵成立。这里控制一段门槛，尚未控制全部排名。关键在于右侧能接到另一个停止比较的终点。

## 1　陈述

令 $Y$ 为有限维标准高斯，$Z_i=\langle a_i,Y\rangle$，$\|a_i\|=1$，权重 $w_i>0$ 合计 $\omega\le1$。写
$$
 G(x)=2\bar\Phi(x),\quad R(x)=2\phi(x)/G(x),\quad
 T(x)=-\log G(x),\quad z(t)=T^{-1}(t),\qquad x,t\ge0 ,
$$
$$
 H(t)=e^t\sum_i w_i\mathbf1_{\{|Z_i|\ge z(t)\}} .
$$
令 $K$ 为底层高斯空间的中心对称开凸集，可以为空。取 $h\ge1,\ 20\le A\le B\le2A,\ 0<d\le1/8$。存在绝对常数 $C$ 使
$$
 \boxed{\quad h\Pr\{Y\in K,\ \sup_{A\le t\le B}H(t)\ge h\}
 \le \mathbb E[\mathbf1_K H(A)]
 + C\omega\left(d+\frac{B-A}{A d^2}+e^{-A}\right).\quad} \tag{1}
$$
特别地，即使 $\Pr(K)$ 很小也无须除以它。原始得分 $H(A)$ 的条件积分会在 [333](333-window-bound.md) 中用到。

取有限档位 $A\le t_1<\cdots<t_n\le B$ 即可。事实上若某子集质量为 $q>0$，可取见证档位 $\max(A,\log(h/q))$，只保留不超过 $B$ 的值。$H$ 每段先递增再向下跳，跳点本身保留较大值，故上确界能达到。并列投影无须拆开。

## 2　把一次选择写成沿投影移动的记录

沿用 [188 第 1–3 节](../182-216/188-records.md) 的构造。记 $z_k=z(t_k)$，
$$
 f_k(x)=\exp[-R(z_k)(z_k-x)_+/d],\quad
 S_k=e^{t_k}\sum_j w_j f_k(|Z_j|),\quad D=dh .
$$
在 $[(1-d)h,h]$ 均匀选择高度，按顺序选择第一个 $S_k$ 达到它的档位。未选中时给零分。写 $J_i$ 为所选档 $e^{t_k}f_k(|Z_i|)$ 对高度的平均，则
$$
 (1-d/2)h\Pr(K,\max_k H(t_k)\ge h)\le\sum_i w_i\mathbb E[\mathbf1_K J_i].
$$
固定 $i$。沿 $a_i$ 正向取 $x=|Z_i|$，写 $Y=V+xa_i$，$V$ 是正交补上的标准高斯。负向按中心对称性整体变号。其余投影适当变号后为 $r_j x+V_j$，$r_j=|\langle a_i,a_j\rangle|$。写
$$
 P_k(x)=\min\{D,(S_k(x)-(1-d)h)_+\},\quad
 A_k(x)=(P_k(x)-\max_{l<k}P_l(x))_+
$$
（空最大值取零）。选择第 $k$ 档的高度长度是 $A_k(x)$，且 $\sum_k A_k(x)\le D$。

令 $u=T(x)-t_k$。$u<-A/2$ 的部分可在换元前去掉，其对 $J_i$ 的贡献不超过 $e^{B-A/(2d)}\le e^{-2A}$，因为凸性给出 $f_k(x)\le e^{u/d}$。余下换元，$T(|Z_i|)$ 的密度为 $e^{-t}$，故固定 $V$ 后的积分至多
$$
 e^{-2A}+\int_{-A/2}^\infty e^{-u-(-u)_+/d}
 \frac1D\sum_k A_k(x_k)\mathbf1_{\{V+x_k a_i\in K\}}\,du ,
 \qquad x_k=z(t_k+u).
$$

## 3　记录减少量的统一估计

固定 $u$，令 $l=z(A+u),\,v=z(B+u)$。由 Mills 界，$z(s)^2\ge s$ 对 $s\ge10$ 成立，并且 $z'(s)=1/R(z(s))\le1/z(s)$。从而
$$
 0\le (v-l)/l\le 2(B-A)/A=:\gamma .
$$
把 $A_k(x_k)>0$ 的下标依次列作 $k_1,\ldots,k_p$，记 $y_s=x_{k_s}$。由 188 式 (3) 的望远镜求和，带指示的和除以 $D$ 至多
$$
 \mathbf1_{\{\exists x\in[l,v]:\,V+xa_i\in K\}}
 +D^{-1}\sum_{s<p}[P_{k_s}(y_s)-P_{k_s}(y_{s+1})]_+ . \tag{2}
$$
若所有指示均为零，直接成立。否则去掉全部指示再求和。

置 $M=\sup_{y\ge0}\sum_j w_j\mathbf1_{\{|V_j|\ge y\}}/G(y)$。由 [306 式 (4)](../305-309/306-smoothed-maximal.md) 标准化非零残差可得 $\Pr(M>t)\le\min(1,e/t)$。零残差仅在 $y=0$ 处被计入。这里不用把 $r_j$ 划分成不同组。

在 $P_k$ 尚未截断时，$S_k\le h$。对 $x>0$，只有 $r_j x+V_j<0$ 的项可能使其减少。若进一步要求 $r_j R(z_k)x\ge b\ge0$，这些项对 $S_k$ 的贡献至多为
$$
 \min\{h,M e^{-b}/(1-d)\}.
$$
确实，把 $f_k$ 写成 $\Pr(|r_j x+V_j|\ge z_k-d E/R(z_k))$，其中 $E$ 为独立单位指数变量。相应的 $|V_j|$ 至少是 $z_k+(b-dE)/R(z_k)$。由 $T$ 的凸性（负半轴延拓为零）及 $\mathbb E e^{dE}=1/(1-d)$ 得到上界。对 $b$ 积分，逐项产生因子 $r_jR(z_k)x$，故几乎处处有
$$
 [-P_k'(x)]_+\le \frac{h}{dx}
 \left(1+\log_+\frac{M}{h(1-d)}\right).
$$
在截断处导数几乎处处为零。各 $[y_s,y_{s+1}]$ 内部不交，故 (2) 第二项的期望至多为 $C\log(v/l)/d^2\le C\gamma/d^2$。这是利用同一残差上的确定性上界，未对随机选出的档位假设独立。

## 4　进入凸集的部分

令 $I(V)=\{x:V+xa_i\in K\}$，$p=\Pr(I(V)\ne\varnothing)$ 且
$$
 Q(s)=\Pr(I(V)\cap(-\infty,s]\ne\varnothing).
$$
$Q$ 对数凹。事实上 $\{(V,s):\exists x\le s,\ V+xa_i\in K\}$ 为凸集，把其指示乘正交补高斯密度后应用 Prékopa 定理即可。开集情形下存在性也可通过有理数检验。由 $I(-V)=-I(V)$ 得 $Q(0)\ge p/2$。当 $p>0$ 时，
$$
 Q(v)-Q(l)\le Q(v)\frac{v-l}{v}\log\frac{Q(v)}{Q(0)}\le\gamma\log2 .
$$
当 $p=0$ 时左侧为零。因为每条截面是区间，(2) 第一项的期望至多 $\Pr(V+la_i\in K)+\gamma\log2$。

对 $u\ge0$，将第一部分按 $e^{-u}$ 积分恰为
$\mathbb E[\mathbf1_K e^A\mathbf1_{\{|Z_i|\ge z(A)\}}]$。负半轴上权重的积分至多 $d/(1-d)$。合并误差并按 $w_i$ 求和，再用 $\mathbb E[\mathbf1_K H(A)]\le\omega$ 除去因子 $1-d/2$，即得 (1)。
