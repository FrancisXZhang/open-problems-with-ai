# 618　允许相关项数增长时的布朗桥极限

2026-12-14。解析证明草稿，待独立复核。将 [617](617-bridge-maximum.md) 推广到随项数变化的原 p 值。这里对原 p 值只要求各个边际均匀。

## 1　定理

共有 $m$ 项，前 $k=k_m$ 项任意相关，其余项相互独立且与前 $k$ 项独立，均为均匀 p 值。令 $F_m$ 表示水平 $\alpha_m$ 的等权 Simes 拒绝概率。设
$$
 k/\sqrt m\to A\in(0,\infty),\qquad
 \delta_m\sqrt m=(1-\alpha_m)\sqrt m\to c\in[0,\infty).
$$
假设前 $k$ 项的随机经验测度 $\nu_m=k^{-1}\sum_{i=1}^k\delta_{p_i}$ 依分布收敛到随机概率测度 $\nu$，空间取 $[0,1]$ 上概率测度的弱拓扑。则 $\nu$ 的期望测度仍为均匀分布。取与 $\nu$ 独立、从 0 到 $A+c$ 的单位时间布朗桥，记其运行最大值为 $M_t$，首次达到高度 $b$ 的时间为 $\tau_b$。置
$$
 E=\{ M_t>A\nu([0,t])\ \text{对每个 }0<t\le1\},\qquad
 \Psi(A,c;\nu)=\mathbb E[\mathbf1_E/(1-\tau_A)].
$$
则
$$
 \boxed{\qquad
 \liminf_m \frac{1-F_m}{\delta_m}\ \ge\ \Psi(A,c;\nu),\qquad
 c>0\ \Longrightarrow\quad
 \lim_m \frac{1-F_m}{\delta_m}=\Psi(A,c;\nu).
 \qquad} \tag{1}
$$
在 $c=0$ 时，此处只证明下界。第 [615](615-critical-density.md) 篇固定有限个重复组时可取等号。后面 [619](619-endpoint-control.md) 另给一种可以取等号的条件。

## 2　未条件化的随机测度

令 $t_m=\alpha_m/m$。按照 [609](../607-614/609-basin-sizes.md) 抽取未条件化映射，独立于原 p 值，得到各根质量 $V_i=t_mN_i$。记
$$
 U_m(s)=\sum_{i\le k}V_i\mathbf1_{\{p_i\le s\}},\quad
 Y_m=1-U_m(1),\quad
 E_m=\{U_m(s)<s\ \text{对每个 }0<s\le1\}.
$$
非负质量下，某个成功集存在等价于有 $s>0$ 满足 $U_m(s)\ge s$，因为可以取阈值以内的全部项。由 [603 式 (2)](../603-606/603-random-mapping.md)，
$$
 (1-F_m)/\delta_m=\mathbb E[\mathbf1_{E_m}/Y_m]. \tag{2}
$$

对任意固定网格 $0=s_0<s_1<\cdots<s_l=1$，有联合依分布收敛
$$
 (U_m(s_j))_{1\le j\le l}
 \ \Longrightarrow\ (\tau_{A\nu([0,s_j])})_{1\le j\le l}. \tag{3}
$$
事实上，所有确定端点在极限测度下几乎必然无原子，这是对连续函数取期望得到期望测度均匀的推论。故各格中的根数除以 $\sqrt m$ 联合依分布趋于 $A$ 乘相应的 $\nu$ 质量。给定根数，映射独立于 p 值，合并一格内所有根到一个根不改变这格的总质量。若一列确定根数除以 $\sqrt m$ 后有极限且每格极限为正，(3) 就是 [615](615-critical-density.md) 与 [617 第 1 节](617-bridge-maximum.md)。若有若干格的极限为零，它们全部根数 $r=o(\sqrt m)$，质量期望由 [609 式 (2)](../607-614/609-basin-sizes.md) 至多 $Cr/\sqrt m$。只求其余格的边际时，可将这 $r$ 个根并入 0。此时标签数 $m-r$，单项质量不变，空余量 $\delta_m+r t_m$，两项缩放极限不变。

为说明从确定根数到随机根数的过渡，对任意有界连续测试函数考虑其条件期望。极限核关于各格高度连续，因为对任意确定高度，桥的首次到达时间向下连续且向上连续几乎必然，见 [617 第 1 节](617-bridge-maximum.md)。高度 0 或 $A$ 同样可用。给定一列格比例向量，确定根数论证对每个收敛子列都成立。由格比例单纯形的紧性，条件期望与在当前比例上代入极限核的差一致趋零。再用格比例的分布收敛，得到 (3)。

## 3　有限网格到全路径

先将 (2) 的权函数换成 $f_L(y)=\min(L,1/y)$，在 $y=0$ 处取 $L$。固定 $0<h<1/2$，只要求 $[h,1]$ 上的全部严格不等式。

取网格 $h=u_0<u_1<\cdots<u_l=1$。必要条件为 $U_m(u_j)<u_j$ 对所有 $j$ 成立。充分条件可取 $U_m(u_j)<u_{j-1}$ 对所有 $j\ge1$ 成立，由累积质量不减即可。每个比较点在 (3) 的极限下均为连续点，因为比较的时间为正，正高度的首次到达时间有密度，零高度对应零时刻。故两个有限事件各自乘 $f_L(Y_m)$ 的期望收敛。

给定 $\nu$，极限中的 $\tau_{A\nu([0,u_j])}<s$ 几乎必然等价于 $M_s>A\nu([0,u_j])$。使用逐渐加密的嵌套网格。若 $M_t-A\nu([0,t])$ 在 $[h,1]$ 上最小值为正，则由 $M$ 一致连续，充分条件最终成立。若最小值为负，取到负值的点右侧足够近的网格点就违反必要条件，终点本身已包含在网格中。等号情形由 [617 式 (5)](617-bridge-maximum.md) 为零概率。由此得到截断后在 $[h,1]$ 上的期望收敛。

## 4　原点附近不会遗失越线

对 $u/2<s\le u$，若 $U_m(s)\ge s$，则
$$
 \sum_{i=1}^k\mathbf1_{\{p_i\le u\}}\min(u,V_i)\ge u/2 .
$$
由 [609 式 (6)](../607-614/609-basin-sizes.md) 和映射独立于 p 值，上述事件的概率至多 $Ck\sqrt{t_m u}$。对 $u=h,h/2,\dots$ 求和得 $C k\sqrt{t_m h}=O(\sqrt h)$。桥上的相应估计为 [617 式 (4)](617-bridge-maximum.md)。固定截断高度 $L$ 后可令 $h\downarrow0$，得到
$$
 \lim_m\mathbb E[\mathbf1_{E_m}f_L(Y_m)]
 =\mathbb E[\mathbf1_E f_L(1-\tau_A)]. \tag{4}
$$
令 $L\uparrow\infty$ 即得 (1) 的下界。

## 5　正 $c$ 时去掉截断

由 [604 式 (1)](../603-606/604-rooted-forest.md)，未条件化的映射满足
$$
 \mathbb E(1/Y_m)=\frac{\delta_m+k t_m}{\delta_m}
 \ \longrightarrow\ \frac{A+c}{c}
 =\mathbb E\frac1{1-\tau_A}.
$$
最后一步见 [617 第 3 节](617-bridge-maximum.md)。由 (3)，$\mathbb E f_L(Y_m)\to\mathbb E f_L(1-\tau_A)$，相减即知去掉截断的误差在先取 $m$ 上极限再令 $L$ 增大时趋于零。此处使用了 $c>0$。这证明 (1)。
