# 1158　权重比例悬殊时，两类共同尾部仍有可量化的损失

2026-12-15。解析证明草稿，待独立复核。采用 [1157](1157-logarithmic-weights.md) 的设定。每类 $L$ 选一个剩余标准正态 $U_L=V_{i_L}$，记 $\rho_{LM}=\operatorname{Corr}(U_L,U_M)$，令 $\theta$ 为不同类相关绝对值的最大极限，只有一类时取零。由 1157 式 (5)，$\theta<1$。设
$$
                 P_2=\sum_{L<M} q_L q_M \rho_{LM}^2
$$
其中类的次序任取。

## 1　把两类的质量合起来再平分

用 $b(u)=G^{-1}(\beta u)$，$J(u,v)=\Pr(|U_L|\ge b(u),\ |U_M|\ge b(v))$。令 $u=q_L,\ v=q_M,\ s=u+v$，
$$
           H_{LM}=J(s,s)-J(u,s)-J(s,v).
$$
如 [1153 第 1 节](../1143-1156/1153-light-overlaps.md)，对某 $\lambda>0$，
$$
 \frac{\Pr(S,E)-\sum_L\Pr(S_L,E)}{D}
     \le\sum_{L<M} H_{LM}
                 +O\!\left(e^{-(1/(1+\theta)+\lambda)b^2}\right).    \tag{1}
$$
该估计不需 $u,v$ 有正下界。事实上 1157 式 (5) 保证在给定 $X=x,\ |x|<a$ 后，全部 $Y_i$ 与各自 $U_L$ 相差至多 $e^{-\gamma b^2/2}$，例外概率小于任意给定的 $e^{-N b^2}$。去掉门槛偏移的密度估计只用门槛至少为 $b$。三类活跃部分仍用 $3/(2+4\theta)>1/(1+\theta)$。因而 1153 式 (5) 的推导适用。

令 $f(x)=J(x,s)$，$f(0)=0$。$f$ 凹，因为给定第一项的绝对值时，另一项超过固定门槛的概率随该绝对值不减。由二元分布的对称性，$-H_{LM}=f(u)+f(v)-f(s)$。函数 $f(x)-(x/s)f(s)$ 非负且凹。在 $[0,s/2]$ 用弦下界，得到
$$
       -H_{LM}\ge\frac{2\min(u,v)}s\big[f(s/2)-f(s)/2\big]\ge0.     \tag{2}
$$
这一步避免在不等比例上直接套用固定比例的联合尾极限。

若 $\theta>0$，选达到该极限的一对。以 $b(s)$ 为基准，由 1153 式 (6) 对固定比例 $1/2,1$ 的证明，
$$
      f(s)=e^{-[1/(1+\theta)+o(1)]b^2},\qquad
               f(s/2)/f(s)\longrightarrow 2^{-1/(1+\theta)}>1/2 .
$$
此处只需 $b(s)/b\to1$。由 $\min(u,v)\ge\xi=\beta^{o(1)}$，(2) 给出 $-H_{LM}\ge e^{-[1/(1+\theta)+o(1)]b^2}$。该损失比 (1) 中的误差和 $\beta^2$ 都大一个趋于无穷的因子。由 1157 式 (2)、(6) 及 $\Pr(F)\ge\alpha$，吸收各项 $C r_i^2$ 后得到矛盾。因此 $\theta=0$。

## 2　相关趋零时的定量下界

将证对某固定 $c_1>0$，
$$
                      -H_{LM}\ge c_1\beta^2 b^2 u v\,\rho_{LM}^2 .   \tag{3}
$$
记 $z=b(s)$，$r=|\rho_{LM}|\to0$，$\sigma=\sqrt{1-r^2}$，
$$
             h(x)=\Pr(|N(rx,\sigma^2)|\ge z).
$$
对 $z\le x\le2z$，
$$
 h'(x)=\frac{2r}{\sigma}\phi(z)
       \exp\!\left[-\frac{r^2(x^2+z^2)}{2\sigma^2}\right]
                            \sinh(r x z/\sigma^2)
      \ge c r^2 x z\,\phi(z).                                       \tag{4}
$$
事实上 $y=r x z/\sigma^2$ 满足 $r^2(x^2+z^2)/(2\sigma^2)\le y/2$ 最终成立。对 $y\ge0$ 用 $e^{-y/2}\sinh y\ge c y$，可由零处的极限、无穷处增长及中间连续性得到。这里不要求 $r b^2$ 有界。

按第一项的双侧 p 值作变量，
$$
 f(s/2)-f(s)/2
   =\frac{\beta s}{2}\int_0^1
                [h(b(ls/2))-h(b(ls))]\,dl .
$$
取 $1/2\le l\le1$，两个分位数都在 $[z,2z]$ 内，且相差至少 $(\log 2)/(3z)$，由正态风险率上界积分得到。用 (4) 以及 $2\phi(z)\ge zG(z)=z\beta s$，得
$$
               f(s/2)-f(s)/2\ge c(\beta s)^2 b^2 r^2 .
$$
结合 (2) 与 $s\min(u,v)\ge uv$ 即得 (3)。

## 3　初步尺度与剩余的任务

$\theta=0$ 时，(1) 中的误差可写为 $O(\beta^{2+\eta_0})$，对某固定 $\eta_0>0$ 成立。由 (3) 与 1157 式 (6)，
$$
   \frac{\Pr(S,E)}{D\beta}
      \le1-c_2\left[b^2\sum_i\omega_i r_i^2+\xi b B_0+
                    \beta b^2 P_2\right]+C\beta^{1+\eta_0}.          \tag{5}
$$
用 1157 式 (2) 及 $b\to\infty$，得
$$
        b^2\sum_i\omega_i r_i^2+\xi b B_0+\beta b^2 P_2\le C\beta .
$$
特别地，
$$
                R\le\beta^{1/2+o(1)},\qquad
                     B_0\le\beta^{1+o(1)} .                         \tag{6}
$$
为完成合并，希望 $B_0$ 比 $\beta\xi$ 小一个幂次。(6) 还不够。下一步将在 $a$ 的两个范围内分别改进过渡区间下界。对于 $a$ 较大的范围，还将用 (5) 中的 $P_2$ 吸收不同类之间的相关误差。
