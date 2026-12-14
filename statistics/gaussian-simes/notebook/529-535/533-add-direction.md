# 533　最坏的有限加权表必须经得起增加任意方向

2026-12-14。变分条件草稿，待独立复核。由 [529](529-finite-extremizer.md) 可以先在固定秩上限、任意有限项数中取到最优表，再向其中增加一项。这里只讨论有严格正超额时所需的条件。

## 1　两个优化问题

固定水平时，取能出现严格超额的最小秩 $d$，在该秩取 $F$ 最大的表。若同时优化水平，则取能在某一水平出现严格超额的最小秩，在该秩最大化 $F-\alpha$。两种情形下都取达到相应最大值的最少项数表。其方向张成 $\mathbb R^d$，权重正且直线互异。$d\ge2$。

用未归一化参数 $t_i=\alpha w_i$。沿用 [530](530-switch-cost.md) 的记号，几乎处处入选集 $A=A(\theta)$ 和其中绝对投影最小的指标 $i_*=i_*(\theta)$ 都唯一。置
$$
 t(A)=\sum_{i\in A}t_i,\quad c=c_A(\theta),\quad z=z_{t(A)},\quad r=z/c,
 \qquad \ell(\theta)=\frac{f_d(r)}{c g(z)} .
$$
对每条单位方向 $v$，定义
$$
 \Lambda(v)=\int\ell(\theta)\,\mathbf1_{\{|\langle v,\theta\rangle|\ge c\}}\,d\sigma(\theta).
$$
则存在 $\lambda>0$，使
$$
 \boxed{\quad\Lambda(u_i)=\lambda\ \text{对每个旧方向成立},\qquad
           \Lambda(v)\le\lambda\ \text{对任意单位方向成立}.\quad}
$$
固定水平时 $\lambda=\int t(A)\ell\,d\sigma/\alpha$，等于原表保持归一化权重不变时对水平的导数。联合优化时另有 $\lambda=1$。

## 2　求导与新增方向

每个旧分支关于其总参数的导数是 $f_d(z/c)/(c g(z))$。对本表的足够小扰动，旧的非空集合总参数在 $(0,1)$ 的一个紧子区间上。导数一致有界，因为 $c\downarrow0$ 时分子指数衰减。有限最大值在唯一胜出点处对旧参数求导，只需对入选集求导。结合支配收敛和前缀性质，得 $\partial F/\partial t_i=\Lambda(u_i)$。两项间的质量转移说明各导数相等，按 $w_i$ 加权平均得到 $\lambda$。若联合优化，对每个 $t_i$ 可独立扰动，故 $\lambda=1$。这一段也可参见 [28](../001-050/28-stationarity.md)。

增加一个参数为 $h>0$ 的新方向 $v$。固定水平时将旧参数乘以 $1-h/\alpha$，联合优化时保持旧参数不变。在 $h=0$ 处，新项单独构成的分支值为零。原表张成满秩，故 $V$ 连续且处处正，有正最小值。新项单独的分支至多为 $S_d(z_h)\to0$，对充分小的 $h$ 可统一忽略。其余分支至少含一项旧参数，导数仍一致有界。

对几乎处处的 $\theta$，$h=0$ 时的胜出分支只有原入选集，以及在 $|\langle v,\theta\rangle|\ge c$ 时将新项并入该集合得到的分支。因为去掉零质量的新项不会降低分支值，且原入选集唯一。并列时扩充后的分支右导数更大，差为 $\ell$。有限最大值的右导数是全部并列胜出分支右导数中的最大者。于是新增一项后，目标函数在零点的右导数为
$$
 \begin{cases}
 \Lambda(v)-\displaystyle\int\ell\,t(A)/\alpha\,d\sigma,&\text{固定水平},\\
 \Lambda(v)-1,&\text{联合优化}.
 \end{cases}
$$
最优性要求右导数非正。特别是该论证不要求候选表有空余名额。它也没有将新方向取在所优化的秩上限之外。

## 3　转动原有方向

对任意 $i$，在球面切空间内改变 $u_i$，可得
$$
 \int_{\{i_*=i\}}\frac{r f_d(r)}{c}\,
 \operatorname{sign}(\langle u_i,\theta\rangle)
 (I-u_i u_i^\top)\theta\,d\sigma(\theta)=0 .
$$
事实上只在 $i$ 为入选集最小绝对投影项时才有非零的一阶变化，系数为 $K_c$。第 530 篇的 Lipschitz 界允许交换求导与积分。

若 $\sigma\{i_*=i\}>0$，则 $\Lambda$ 在 $u_i$ 附近还有严格下降。固定任意切向单位向量 $b$，上式沿 $b$ 的分量为零。故在 $i_*=i$ 上，$\operatorname{sign}(\langle u_i,\theta\rangle)\langle b,\theta\rangle$ 的两种符号各占正测度，等号只在零测集上。让 $v=u_i\cos s+b\sin s$、$s\downarrow0$，则负号部分在极限丢失，正号部分保留。其余位置原本严格的入选或排除条件几乎处处保持。支配收敛给出严格小于 $\lambda$ 的极限。对任何趋向 $u_i$ 的非重合方向序列，都可抽出切向趋于某个 $b$ 的子列，论证相同。因此在充分小的去心邻域内有统一的正差距。

这个现象解释了为何只检查旧方向很近的新增方向可能得不到矛盾。平面上的整个方向函数可按 [534](534-planar-insertion.md) 计算。
