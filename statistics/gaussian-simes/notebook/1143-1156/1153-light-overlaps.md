# 1153　不同类之间的重叠，排除非零极限相关

2026-12-15。解析证明草稿，待独立复核。沿用 [1150](1150-many-light.md) 至 [1152](1152-light-dispersion.md)。每类 $L$ 选一项 $i_L$，写 $U_L=V_{i_L}$。向量 $(U_L)_L$ 与 $X$ 独立，$U_L$ 之间可相关。记
$$
      \theta=\max_{L\ne M}\lim|\operatorname{Corr}(U_L,U_M)|<1 .
$$
只有一类时取 $\theta=0$。将证反例序列必满足
$$
       \theta=0,\qquad b^2 R^2=O(\beta),\qquad
                         b(d+a\Delta r)=O(\beta).                   \tag{1}
$$

## 1　条件于中心区间后，只需对类对计算

令 $z(u)=G^{-1}(\beta u)$，$\nu\le u\le1$，有
$$
             z(u)=b-\log(u)/b+O(b^{-3})
$$
一致成立，对 $s\le g(s)/G(s)\le s+1/s$ 从 $b$ 起积分即可。取 $\delta=e^{-\gamma b^2/2}$，$\gamma$ 来自 1151。给定 $X=x,\ |x|\le a$，有
$$
  \Pr\{\exists L,\ i\in L:\ |Y_i-U_L|>\delta\mid X=x\}
                         \le C_N e^{-N b^2}                          \tag{2}
$$
对每个固定 $N>0$ 最终成立。因为均值至多 $aR$，条件标准差至多 $C(d+R^2)$。下面只在未排除的样本上计数。

记某类活跃指至少一项绝对值不小于 $b$。若至多两类活跃，则对 $\mathbf1_S-\sum_L\mathbf1_{S_L}$ 有如下上界。
* 正贡献要求恰有两类 $L,M$ 活跃，二者合用能成功，单独都不能。因而对 $K=L,M$ 有
$$
        z(q_L+q_M)-\delta\le |U_K|<z(q_K)+\delta .
$$
* 若 $|U_K|\ge z(q_K)+\delta$ 对 $K=L,M$ 都成立，两类各自全部成员均成功，贡献为 $-1$。上述正贡献情形不发生。

在至多两类活跃的前提下，满足第二条的类对唯一。若某个第一条的放宽矩形又包含其他无关样本，只增加上界。因此可以把上述矩形之和减去第二条的象限之和。若至少三类活跃，该上界至多需要再补一个只依赖 $k$ 的常数。三类活跃要求三个不同的 $|U|$ 至少为 $b-\delta$。用任意三项带符号和的方差至多 $3+6\theta+o(1)$ 得其概率上界
$$
              C\exp\{-[3/(2+4\theta)+o(1)]b^2\}.                    \tag{3}
$$
指数系数严格大于 $1/(1+\theta)$，且 $\theta=0$ 时严格大于 1。

定义未偏移的联合尾概率
$$
      J_{LM}(u,v)=\Pr\{|U_L|\ge z(u),\ |U_M|\ge z(v)\},
      \qquad J_{LM}=J_{LM}(1,1) .
$$
把上述矩形和象限门槛中的 $\delta$ 去掉。每对的误差至多
$$
             C\delta\exp\{-[1/(1+\theta)+o(1)]b^2\}.                 \tag{4}
$$
事实上在两个绝对坐标均至少为 $b-\delta$ 的区域内，联合密度至多 $C\exp(-(x^2+y^2)/(2(1+|\rho|)))$，其中 $\rho$ 是该对相关，$|\rho|$ 与 1 保持正距离。先在一个坐标宽 $2\delta$ 的区间上积分，再对另一个坐标的尾部积分即可。三类和两类估计用的是残差代表，与 $E$ 独立。将 (2) 至 (4) 合并，记 $u=q_L,\ v=q_M,\ s=u+v$，得某个 $\xi>0$ 使
$$
 \begin{aligned}
   \frac{\Pr(S,E)-\sum_L\Pr(S_L,E)}{D}
      &\le \sum_{L<M} H_{LM}
                    +O(e^{-(1/(1+\theta)+\xi)b^2}),\\
   H_{LM}&=J_{LM}(s,s)-J_{LM}(u,s)-J_{LM}(s,v).
 \end{aligned}                                                       \tag{5}
$$
类的次序任取。式中 $J_{LM}(u,v)$ 在矩形与象限之间恰好消去。

## 2　符号与严格量级

每个 $H_{LM}\le0$。这是 [54 第 1 节](../051-100/54-three-high.md) 的二元事实，用质量 $\beta u,\beta v$。在给定第一个绝对坐标后，另一个绝对坐标超过固定门槛的概率随第一个坐标不减，因而 $J_{LM}(u,s)\ge(u/s)J_{LM}(s,s)$，另一项同理。

若 $\theta>0$，选达到 $\theta$ 的一对，调号使其相关 $\rho\to\theta$。沿已取子列，$u,v$ 的极限 $u_*,v_*$ 都为正。令 $\lambda=1/(1+\theta)$。有
$$
    J_{LM}=\exp\{-[\lambda+o(1)]b^2\},\qquad
       \frac{J_{LM}(u,v)}{J_{LM}}\longrightarrow (u_*v_*)^\lambda .   \tag{6}
$$
为核查此式，在正象限令 $x=b+l/b,\ y=b+m/b$，提出密度在 $(b,b)$ 处的值及 $b^{-2}$。剩下的被积函数是
$$
 \exp\!\left[-\frac{l+m}{1+\rho}
        -\frac{l^2-2\rho lm+m^2}{2(1-\rho^2)b^2}\right].
$$
积分下端趋于 $-\log u_*,-\log v_*$，均非负。由 $e^{-(l+m)/2}$ 控制，用支配收敛。负象限相同，反号象限将 $\rho$ 换为 $-\rho$，提出的密度指数严格更小，故可忽略。得到 (6)。

所以 $-H_{LM}/J_{LM}$ 趋于
$$
             (u_*+v_*)^\lambda
                [u_*^\lambda+v_*^\lambda-(u_*+v_*)^\lambda]>0 .
$$
这里用 $0<\lambda<1$。由 (5)，当 $\theta>0$ 时，至少可从类内概率之和减去 $c D J_{LM}$。特别地，$J_{LM}/\beta^2\to\infty$。若 $\theta=0$，(5) 仅用二元符号即得总误差 $o(D\beta^2)$，无需对接近零的相关作严格量级估计。

## 3　回代

把上述上界及 1152 式 (1) 代入 1150 式 (1)，再用 1150 式 (2)。当 $\theta>0$，选择第 2 节的那一对，有
$$
      c b^2 R^2+c b(d+a\Delta r)+c J_{LM}/\beta
                          \le C(R^2+\beta).
$$
吸收 $C R^2$ 后与 $J_{LM}/\beta^2\to\infty$ 矛盾。因此 $\theta=0$。此时去掉 $J_{LM}$ 项仍有同一估计，推出 (1)。只剩一类时 (5) 左边恒等于零，推理同样成立。
