# 625　临界分块若有严格超额，最小值不能在零端点

2026-12-14。解析证明草稿，待独立复核。采用 [621](621-bridge-compactness.md) 的高斯随机测度 $\nu_\mu$、[622](622-critical-minimum.md) 的最小值 $b(A)$，以及 [624](624-bridge-comparison.md) 的 $\Xi,L_x$。不假设任何低维 Simes 猜想。

**定理。** 固定 $A>0$。对任意 $\mu$ 都有
$$
 \boxed{\qquad
 \liminf_{c\downarrow0}\Xi(A,c;\nu_\mu)\ \ge\ \int L_x\,d\mu(x)
 \ \ge\ b(A).
 \qquad} \tag{1}
$$
若 $V(\mu)>0$，第二个不等号严格。因此，若 $b(A)<1$，所有达到 $b(A)$ 的 $(c,\operatorname{Law}(\nu_\mu))$ 构成紧集，且 $c$ 有严格正下界和有限上界，$V(\mu)$ 也有严格正下界。特别地
$$
 b(A)<1\quad\Longrightarrow\quad b(A,0)>b(A). \tag{2}
$$

## 1　先抽随机有限表

若 $w_x=\mu\{u:|\langle x,u\rangle|=1\}=1$ 对某个 $x$ 成立，则全部是同一条单位直线，对每种质量比值都为 1，(1) 直接成立。其余情形有 $w_x<1$ 对每个 $x$ 成立。

独立抽 $d$ 个向量 $x_j\sim\mu$，使用 [621 第 3 节](621-bridge-compactness.md) 的公共正态和各自的独立噪声，得到 $d$ 个联合标准高斯检验。每项参数 $A/d$。合并完全相同的双侧检验，所得组参数 $a_i$ 等于 $A/d$ 乘组人数。给定向量，两个不同抽次被合并当且仅当其内积的绝对值为 1。任意不同组的绝对相关小于 1。

固定 $c>0$，$H=A+c$。取这些组的 [623](623-endpoint-derivative.md) 的量 $\Xi_R(a,c)$ 再对向量取期望，记为 $\Xi_d(c)$。则
$$
 \lim_{d\to\infty}\Xi_d(c)=\Xi(A,c;\nu_\mu). \tag{3}
$$
因为给定公共正态后，各 p 值独立同分布，经验测度几乎必然弱收敛到 $\nu_\mu$。合并不改变带权经验测度。由 [624 第 1 节](624-bridge-comparison.md) 可知 (3)。所以对任意 $c_n\downarrow0$，可以选 $d_n\to\infty$ 使两边在 $c_n$ 处相差至多 $1/n$。下文的估计对任意这样的双序列成立，不需要假设 (3) 关于 $c$ 一致。

## 2　只数质量不小的组

固定 $0<\eta<1/8$，再取 $0<\epsilon<\eta$ 且 $z_{1-\epsilon}=G^{-1}(1-\epsilon)\le1$。给定组表，独立抽质量 $(v,y)$，密度为
$$
 P_{a,c}=\frac{f_c(y)\prod_i f_{a_i}(v_i)}{f_H(1)},\qquad y=1-\sum_i v_i .
$$
在 $y\le\epsilon$ 时，只数 $v_i\ge\eta$ 的组。若 $p_i>1-y$ 且删掉 $i$ 后剩余组按 $v_{-i}$ 接受，则完整表接受。这些事件的概率和减去两两交集概率和是接受概率的下界。对每一项都先除以 $y$，再按 $P_{a,c}$ 和向量取期望。

对于两个不同组，令 $\sigma_{ij}=\sqrt{1-\rho_{ij}^2}$。由条件正态的密度上界，
$$
 \frac1y\Pr(p_i>1-y,\ p_j>1-y)\le
 \min(1,C\epsilon/\sigma_{ij}).
$$
又 $\mathbf1_{\{v_i,v_j\ge\eta\}}\le v_iv_j/\eta^2$。对于 $i\ne j$ 有
$$
 \mathbb E_P v_i v_j\le a_i a_j/H^2 . \tag{4}
$$
为验证 (4)，先把第 0 项也列入，参数为 $c$。给定任意两个参数 $p,q$ 的总质量 $r$ 后，其一的条件均值为 $rp/(p+q)$。这是因为
$\int_0^r u f_p(u)f_q(r-u)\,du=p g_{p+q}(r)$，用 [615 式 (3)](615-critical-density.md)。所以 $\mathbb E_P v_i=a_i/H$，给定 $v_i$ 后 $\mathbb E_P[v_j\mid v_i]=(1-v_i)a_j/(H-a_i)$，由方差非负得 (4)。

把 $a_i a_j$ 展开成抽次对的和，交集项的总期望至多为
$$
 e(\eta,\epsilon)=\frac1{\eta^2}
 \iint_{\{|\langle x,u\rangle|<1\}}
 \min\left(1,\frac{C\epsilon}{\sqrt{1-\langle x,u\rangle^2}}\right)
 \,d\mu(x)d\mu(u). \tag{5}
$$
这里不包含完全相同的组。固定 $\eta$，由支配收敛，$\epsilon\downarrow0$ 时 (5) 趋于零，无须相关间隔。

## 3　把一个组的质量并入余量

第 $i$ 个单项中除以 $y$ 正好改成条件于 $p_i>1-y$，因为该事件概率为 $y$。令 $r=v_i+y=1-\sum_{j\ne i}v_j$，保留 $r\ge2\eta$ 和 $0<y\le\epsilon$，于是 $v_i\ge\eta$。由核的显式公式，
$$
 \frac{ f_{a_i}(r-y)}{a_i g_{a_i+c}(r)/r}
 =\left(\frac r{r-y}\right)^{3/2}
 \exp\left(\frac{(a_i+c)^2}{2r}-\frac{a_i^2}{2(r-y)}\right)
 \ge \exp(-A^2\epsilon/(4\eta^2)). \tag{6}
$$
在 $[0,1]$ 上取连续函数 $\chi_\eta$，它在 $[0,2\eta]$ 为零，在 $[3\eta,1]$ 为 1，中间线性插值。记 $h_\eta(r)=\chi_\eta(r)/r$，约定 $h_\eta(0)=0$。

用 (6) 放低被积式，注意 $f_H(1)=H g_H(1)$。余下质量的核成为 $K_{a_{-i},a_i+c}$。按 [617 第 2 节](617-bridge-maximum.md) 用桥积分，得到
$$
 \Xi_d(c)\ge
 \frac A H \exp(-A^2\epsilon/(4\eta^2))\,I_c(\epsilon)\,J_{d,c}(\eta,\epsilon)
 -e(\eta,\epsilon),\qquad
 I_c(\epsilon)=\int_0^\epsilon f_c(y)\,dy. \tag{7}
$$
这里 $J_{d,c}$ 由以下抽样定义。

* 从原 $d$ 个抽次中均匀选一个，设其所在组是 $i$。给定表时被选组的概率为 $a_i/A$。由交换性，在无条件期望中直接取第一个抽次也一样。
* 独立抽 $y$，密度为 $\mathbf1_{(0,\epsilon)} f_c/I_c(\epsilon)$。以 $p_i>1-y$ 为条件抽其余 p 值，删除整个第 $i$ 组。记其余 p 值按原抽次平均的概率测度为 $\nu'$，分母为剩余人数。
* 对剩余表计算 [624](624-bridge-comparison.md) 的 $\Psi_{h_\eta}(A-a_i,c+a_i;\nu')$，再对上面的随机性取平均。若没有剩余项，其值直接取 $h_\eta(1)$。

这正是 (6) 中 $1/r$ 与截断共同给出的权函数。式 (7) 已把所有可能小到与 $c$ 同阶或更小的 $a_i$ 放在同一估计内。

## 4　给定一个抽次，先让项数增大和空余参数趋零

固定 $\eta,\epsilon$，沿任意 $d\to\infty,\ c\downarrow0$。由 $y=c^2 u$ 的缩放可知 $I_c(\epsilon)\to1$，上述 $y$ 依概率趋于零。给定第一个向量 $x$，$a_i\to Aw_x$ 几乎必然。给定该组的正态值 $z$，其余未合并项可写为
$$
 W_u+\langle x,u\rangle z,\qquad |z|<G^{-1}(1-y),
$$
其中 $W_u$ 使用 [624 第 3 节](624-bridge-comparison.md) 的独立残差构造，每个抽次另有自己的独立噪声。该等式是给定所有向量后的联合分布等式，由高斯投影直接得到。$z$ 可独立于生成残差所用的正态变量另行抽取。

取 $z=0$ 时，由条件大数定律，删去所有 $u\in D_x$ 后的经验测度几乎必然收敛到 $\nu_x^0$，因为剩余比例趋于 $1-w_x>0$。实际的 $z$ 依概率趋于零，且每个 p 值改变量至多 $|z|$。因此剩余经验测度有相同的分布极限。

更具体地，可先条件于 $x$ 和其他抽次是否落入 $D_x$ 的指示量序列。这些指示量确定剩余参数，给定它们后保留的向量独立同分布于限制测度。给定 $z$ 及各向量后，每个未合并变量的标准差至多 1，偏移绝对值至多 1，所以测度满足 [624 式 (1)](624-bridge-comparison.md)，常数一致。该篇的连续性与 $h_\eta$ 的有界性遂给出
$$
 \lim_{d\to\infty,\,c\downarrow0}J_{d,c}(\eta,\epsilon)
 =\int\Psi_{h_\eta}(A_x,c_x;\nu_x^0)\,d\mu(x).
$$
条件于指示量时参数虽然随 $d$ 改变，但对几乎每条序列有确定的正极限 $A_x$。最后对指示量和 $x$ 用有界收敛即可。

在 (7) 中先取上述双序列，再固定 $\eta$ 令 $\epsilon\downarrow0$，用 (5)。最后 $\eta\downarrow0$，$h_\eta(r)$ 对 $r>0$ 单调趋于 $1/r$。结合 (3) 得 (1) 的第一步。其余比较由 [624 式 (4)](624-bridge-comparison.md)，及 $V(\mu)>0$ 时有正测度的 $x$ 满足该式的严格条件。

## 5　排除零端点

若 $\Psi(A,0;\nu_\mu)=b(A)<1$，则由 [622 式 (3)](622-critical-minimum.md) 有 $V(\mu)>0$。由 (1)、[624 式 (2)](624-bridge-comparison.md) 和零端点右连续性，
$$
 \limsup_{c\downarrow0}\partial_c\Psi(A,c;\nu_\mu)
 \le A\left(b(A)-\int L_x\,d\mu(x)\right)<0 .
$$
由中值定理，充分小的正 $c$ 给出严格更小的值，矛盾。由 [622](622-critical-minimum.md) 的取到性，得到 (2)。该篇式 (6) 排除了 $c\to\infty$，联合下半连续性和 [621](621-bridge-compactness.md) 中包含 $V$ 的紧性给出所述正下界。这里的正下界依赖 $A$ 和最小值，尚未数值化。

**仍未排除的是正 $c$ 处的极小值。** 任何这样的极小值都满足 $\Psi=\Xi$。本篇使用 $c\downarrow0$ 时 $f_c$ 的质量集中在零附近，不能把 (1) 原样用到正 $c$。
