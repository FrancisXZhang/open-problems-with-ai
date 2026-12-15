# 1085　按成功集的权重分段，控制参考坐标移动的概率代价

2026-12-15。解析证明草稿，待独立复核。用 [1082](1082-reference-shift.md) 的记号。取 $0<\alpha\le0.05$，$a_0=1.9599,\ a=G^{-1}(\alpha)\ge a_0$。记 $k$ 为组数，$h=\max_D g_D$，并设
$$
      E(a,c)=\frac{\lambda(a)\sigma}{ac^2}
                  \exp\left(-\frac{a^2c^2}{2\sigma^2}\right),
              \qquad \sigma=\sqrt{1-c^2}.
$$
将证明
$$
 \boxed{\quad
 F-F_0\le\alpha W E(a,c)\,k h^2
 \begin{cases}
 360 & c=0.87,\\
 180 & c=0.90 .
 \end{cases}\quad} \tag{1}
$$
相关下限可向下取至所用的 $c$，$W$ 中也取同一 $\sigma$。当各组等权时 $kh^2=1/k$，这个上界随组数增加而减小。

## 1　随参考坐标绝对值单调的事件

固定各组参考项，按 1082 写 $Z_j=\rho_{ij}x_D+V_j$，$i=i_D$。令 $A$ 为存在成功集且每个入选成员都与本组参考坐标 $x_D$ 同号的事件。即使参考项本身未入选也按其符号判断。它蕴含同号拒绝。固定残差与各 $x_D$ 的符号，$A$ 随各 $|x_D|$ 增大保持成立。

对 $t=2^{-j},\ j=0,1,2,\dots$，令 $F_t$ 表示存在权重在 $(t/2,t]$ 内的成功集这一**事件**。设 $z_t=G^{-1}(\alpha t)$，定义
$$
 \begin{aligned}
 B_t&=\left\{\sum_D\sum_{j\in D} w_j
              \mathbf1_{\{\rho_{ij}|x_D|+|V_j|\ge z_t\}}\ge t/2\right\},
                   \qquad i=i_D,\\
 R_t&=\sum_j R_{tj},\qquad
 R_{tj}=\alpha w_j\,\frac{\mathbf1_{\{|V_j|\ge z_t\}}}{G(|V_j|)} .
 \end{aligned}
$$
$F_t$ 蕴含 $B_t$，且 $B_t$ 也随各 $|x_D|$ 增大保持成立。$R_t$ 只依赖残差。

若 $R_t<1$，令 $\delta=-\log(1-R_t)/(c\lambda(a))$。记 $\tau$ 为将所有 $|x_D|$ 加上 $\delta$、保留符号的映射。按 1082 第 2 节，移去反向成员后仍有非空集合，在移动后满足 $A$。因为原集合的门槛至少为 $z_t$，被移去的质量至多是原质量的 $R_t$ 倍。故
$$
 \mathbf1_{F_t\setminus A}
       \le\mathbf1_{A\cap B_t}(\tau x)-\mathbf1_{A\cap B_t}(x).
 \tag{2}
$$
右边在其他样本上非负。这里使用与参考坐标同号的规则，保证了移动前后事件的单调性。仅要求组内同号时未必有这种单调性。

## 2　带概率因子的移动估计

固定残差，记 $\Pr_x$ 只对独立标准正态 $x_D$ 积分，$b_t=\Pr_x(B_t)$。若 $k\delta\le1/4$，由 1082 第 3 节移动后的密度比至多为 $\exp(\delta\sum_D |x_D|)$。对 (2) 用 Cauchy 不等式，得
$$
  \Pr_x(F_t\setminus A)
   \le \sqrt{b_t}\left\|\exp(\delta\textstyle\sum_D|x_D|)-1\right\|_2
   \le 2 k\delta\sqrt{b_t}.
$$
最后一步对指数函数用 Jensen 不等式，再对 $L^2$ 范数用三角不等式。对一个标准正态 $X$，若 $v=k\delta\le1/4$，
$$
 \mathbb E(e^{v|X|}-1)^2\le
      v^2\mathbb E(X^2 e^{2v|X|})
   \le 2 v^2(1+4v^2)e^{2v^2}<4v^2\quad(v>0).
$$
$v=0$ 时范数为零。若 $k\delta>1/4$，直接用概率上界 $b_t\le\sqrt{b_t}$。因此 $R_t<1$ 时可统一取 $\min(1,4k\delta)\sqrt{b_t}$。由 1082 第 3 节对对数的估计及 $c\lambda(a_0)>2$，
$$
              \Pr_x(F_t\setminus A)\le3kR_t\sqrt{b_t}. \tag{3}
$$
若 $R_t\ge1$，用 $b_t$ 也得 (3)。

## 3　将一个组的残差与外部计数分开

直接把 $R_t$ 与 $b_t$ 视为独立会有问题。每个 $j\in D$ 分别使用 $B_t^{(D)}$，即在 $B_t$ 中将第 $D$ 组的贡献换成全部 $g_D$。该事件包含 $B_t$。其条件概率 $\Pr_x(B_t^{(D)})$ 与 $R_{tj}$ 独立，因为它只依赖其余组的残差。由平方根的凹性，
$$
        \mathbb E[R_{tj}\sqrt{b_t}]
          \le \mathbb E R_{tj}\sqrt{\Pr(B_t^{(D)})}. \tag{4}
$$

在其他组内，$\rho_{ij}|x_D|+|V_j|$ 等于
$\max(|\rho_{ij}x_D+V_j|,|\rho_{ij}x_D-V_j|)$，两项都来自标准正态的绝对值。故各指标的概率至多 $2\alpha t$。各组贡献独立，每组在 $[0,h]$ 内，总期望至多为 $2\alpha t$。和 [1077 第 2 节](../1074-1081/1077-forced-groups.md) 一样，用指数函数的弦控制矩生成函数，再取 $\theta=3/2$，得到
$$
 \Pr(B_t^{(D)})\le
 \exp\left(\frac{\theta g_D}{h}
             -[\theta/2-2\alpha(e^\theta-1)]t/h\right)
       \le \exp(3/2-2t/(5h)).
$$
这里 $e^{3/2}<4.5$。取平方根并用 $x^2 e^{-x/5}\le100 e^{-2}$ 得
$$
               \sqrt{\Pr(B_t^{(D)})}\le 30 (h/t)^2 . \tag{5}
$$
这在右边超过 1 时仍可用。

## 4　对所有权重区间求和

取 $r=5/2$ 对应 $c=0.87$，$r=3$ 对应 $c=0.90$。两种情形均有
$$
       a_0 c^2/\sigma^2>r\lambda(a_0).
$$
因此 $x\mapsto e^{-x^2c^2/(2\sigma^2)}/G(x)^r$ 在 $x\ge a_0$ 递减。由 $\lambda(x)/x$ 递减和 $G(z_t)/G(a)=t$，有 $E(z_t,c)\le t^r E(a,c)$。1082 第 4 节的积分给出
$$
         \mathbb E R_{tj}\le\alpha w_j l_{ij}\, t^r E(a,c),
                       \qquad i=i_D,\ j\in D .
$$
在 (3) 中按 (4)、(5) 逐项取期望，再将各参考项依 $w_i/g_D$ 平均。因为存在任一成功集但没有同号成功集时，必定有某个 $F_t\setminus A$ 发生，所以
$$
       F-F_0\le90 k h^2\alpha W E(a,c)
                         \sum_{\ell=0}^\infty 2^{-\ell(r-2)} .
$$
级数在两种情形下分别小于 4 和等于 2。得到 (1)。本篇所用常数由 [bridge 函数](../checks/check_coherent_groups.py) 额外核验。
