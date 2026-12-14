# 612　任意显著性水平下，前两项以外的质量和二元误差

2026-12-14。解析证明草稿，待独立复核。用 [609](609-basin-sizes.md) 的未条件化映射。仍设
$$
 m\ge16,\quad 2\le k\le\sqrt m,\quad
 t=\alpha/m,\quad \delta=1-\alpha,\quad
 L=\max(1,\lfloor\min(m,\delta^{-2})/16\rfloor).
$$
另记
$$
 w=tL,\qquad \tau=k^2t,\qquad
 \Lambda=1+\log(1/w),\qquad Q=w+\sqrt{\tau w}=t(L+k\sqrt L).
$$
给每个原项分配质量 $V_i=tN_i$，总质量 $T=\sum_i V_i$。大写 $V_i$ 沿原标签编号，小写 $v_i$ 按这些质量从大到小排列。

## 1　条件矩

给定任意一批已揭示名单，如 [609 第 1 节](609-basin-sizes.md)，设还未揭示的一个原项为 $i$。有
$$
 \mathbb E[V_i\mid\text{此前名单}]\le C t\sqrt L,\qquad
 \mathbb E[V_i(1+\log(1/V_i))^2\mid\text{此前名单}]
 \le C t\sqrt L\,\Lambda^2. \tag{1}
$$
所有常数均为绝对常数。先证第一式。[609 式 (2)](609-basin-sizes.md) 积到 $m$，可得 $\mathbb E N_i\le C\sqrt m$，此处及下文均可条件于此前名单。另一方面若还有 $m'$ 个标签，当前单项指向概率为 $t'=t/(1-(m-m')t)$，有 $m't'\le\alpha$。从任一标签到达 $i$ 的路径都不重复顶点。终点为 $i$ 的长度 $h$ 路径至多 $(m')^h$ 种，各条概率为 $(t')^h$。对 $h\ge0$ 求和，得 $\mathbb E N_i\le 1/\delta$，其中长度零计入 $i$ 自身。两界合并即得第一式。

对第二式，在 $V_i\ge w$ 部分用第一式即可。在 $V_i<w$ 部分，将对数平方放大到 $2\Lambda^2+2\log^2(w/V_i)$。后一项按 $2^{-h-1}w<V_i\le2^{-h}w$，$h\ge0$ 求和，每段至多
$$
 C(1+h)^2 2^{-h} w \sqrt{2^h t/w}
$$
仍由 [609 式 (2)](609-basin-sizes.md) 得到。总和至多 $C\sqrt{tw}=C t\sqrt L$。

## 2　归一化超额的另一条界

对 $H_2=\sum_{i\ge2}v_i(1+\log(1/v_i))^2$，有
$$
 T H_2\le 2\sum_{i\ne j}V_i V_j(1+\log(1/V_i))^2.
$$
因为第二大及以后的质量均至多 $T/2$。先揭示 $i$，再用 (1) 控制 $j$，得
$$
 \boxed{\quad \mathbb E(T H_2)\le C k^2 t^2L\Lambda^2=C\tau w\Lambda^2.\quad} \tag{2}
$$
由 [608 式 (1)](608-secondary-mass.md)，这也控制 $\mathbb E(1-B)_+$。若把 $H_2$ 的求和从第一项开始，右边会多出单项二次矩。特别是 $L\gg k^2$ 时，(1) 的两次使用只适用于不同标签。

## 3　指定一对时，全部质量的尺度

记 $E_{ij}=\{L\le N_i,N_j<2L\}$。存在绝对常数 $C_0\ge4$ 和 $c>0$，使
$$
 \Pr(E_{ij},\ T\le C_0 Q)\ge c/L . \tag{3}
$$
在 $E_{ij}$ 上给定两份名单，这两项合计至多 $4w$，其余项条件期望之和由 (1) 至多 $C k t\sqrt L$。用 Markov 不等式保证条件概率至少一半，再用 [609 式 (5)](609-basin-sizes.md)。

这里没有断言不同对的事件互不相交。[613](613-moving-band.md) 对同一张表给出可在多对上相加的增益，[614](614-all-level-sparse.md) 再对每一对分别使用 (3)。
