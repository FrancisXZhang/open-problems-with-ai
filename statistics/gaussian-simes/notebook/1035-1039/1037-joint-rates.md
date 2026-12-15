# 1037　行约束与显著性水平同时变化时的匹配上下界

2026-12-15。解析证明草稿，待独立复核。加强 [1032 第 5 节](../1029-1034/1032-growing-sharp.md)。一般双侧高斯 Simes 猜想仍未解决。

## 1　结论

在等权双侧高斯 Simes 检验中，沿用 [1031](../1029-1034/1031-growing-margin.md) 的 $F$ 和
$$
  t=\alpha/m,\qquad z_t=\Phi^{-1}(1-t/2),\qquad
  V=\sum_{i<j}\rho_{ij}^2\sqrt{1-\rho_{ij}^2},\qquad \delta=1-\alpha .
$$
固定 $H_0\ge1,\ c_0>0$ 和 $\theta,\xi\ge0$，要求 $\theta+6\xi<1/200$。假设
$$
           \max_i\sum_{j\ne i}\rho_{ij}^2\le H_0m^\theta,\qquad
                0<\alpha<1,\qquad \delta\ge c_0 m^{-\xi}.
$$
允许奇异相关阵与任意相关符号。则在 $m\to\infty$ 时一致有
$$
     \boxed{\quad
      \alpha-F\ge\left[4\log2\,(1-\theta-\xi)-o(1)\right]
                             \frac{t^2 z_t^2}{\delta}\,V .
     \quad} \tag{1}
$$
此外，若 $0\le\xi<\theta$，取 $\delta=c_0 m^{-\xi}$（$\xi=0$ 时另取 $c_0<1$），则
$$
 \boxed{\quad
    \lim_{m\to\infty}
     \inf_{\substack{R:\,V>0\\ \max_i\sum_{j\ne i}\rho_{ij}^2\le H_0m^\theta}}
        \frac{\delta(\alpha-F)}{t^2 z_t^2 V}
                 =4\log2\,(1-\theta-\xi).
 \quad} \tag{2}
$$
将上式逐行非对角平方和上限改为相关图最大度上限 $H_0m^\theta$，结论仍成立。对 $\xi\ge\theta$ 未证明 (1) 的系数最佳。允许的增长速度仍沿用 [300](../297-300/300-row-tradeoff.md) 的条件，维数起点没有数值化。

## 2　下界

如 [1032 第 5 节](../1029-1034/1032-growing-sharp.md)，取 $D=10^{14}H_0m^\theta T^4\delta^{-4}$，$T=\log(1/t)$，则 [1031 式 (1)](../1029-1034/1031-growing-margin.md) 成立。由 [298 第 1 节](../297-300/298-moving-scales.md)，每个实际合并组的 $\sigma$ 直径至多 $2DK^{-4}=o(1)$。因此每位成员与组内其他成员的相关平方均超过 $1/2$。每组至多 $h=1+2H_0m^\theta$ 项，且 $h\le2D$。由 [1036 式 (1)](1036-imbalance-margin.md)，只需取 $L=2000 h/\delta=O(m^{\theta+\xi})$。故
$$
          \frac{z_{Lt}^2}{z_t^2}\ge 1-\theta-\xi-o(1),
$$
这里用 $T\ge\log m$ 和正态尾分位数渐近式。即得 (1)。

## 3　匹配构造的两道门槛

现在 $0\le\xi<\theta$ 且 $\delta=c_0m^{-\xi}$。改用 $h=\lfloor H_0m^\theta/2\rfloor$。取两个相关为 $r=t^3$ 的标准高斯变量，各有 $h$ 个完全相同的副本，其余 $n=m-2h$ 个坐标相互独立且与两组独立。最大度 $2h-1\le H_0 m^\theta$，故平方和也符合要求。$V=h^2 r^2\sqrt{1-r^2}$。

令外部为 $n$ 个独立单项，$\beta=nt,\ c=1-\beta=\delta+2ht$。则
$$
 c/\delta\to1,\qquad h c\to\infty,\qquad
               e_m=\frac1{hc}+\frac{t}{c^2}=O(m^{-\gamma})
$$
对某个 $\gamma>0$ 成立。可取 $\gamma=\min(\theta-\xi,1-2\xi)$。对 $x=ht$ 或 $2ht$ 均有
$$
          \boxed{\quad
         \mathbb E\left(\frac{cQ(x)}x-1\right)^2\le C e_m .
         \quad} \tag{3}
$$
证明。从 [1029 式 (2)、(3)](../1029-1034/1029-exchange-pair.md) 的斜率与非负截距，得到 $\mathbb E Q(x)\ge x(1/c-t/c^3)$。对任意剩余子集的第一矩，由 [863 第 1 节](../862-868/863-threshold-moments.md) 的路径展开，
$$
               \mathbb E Q(y)\le\sum_{k\ge0}\beta^k(y+kt)
                                \le y/c+t/c^2
$$
在偏移与剩余质量之和小于 1 的范围内成立。用同篇第二矩递推，展开至空集，按路径长度 $k$ 求和，
$$
 \begin{aligned}
 \mathbb E Q(x)^2
 &\le\sum_{k\ge0}\beta^k(x+kt)\left(\frac{x+kt}c+\frac t{c^2}\right)\\
 &\le \frac{x^2}{c^2}+\frac{3tx}{c^3}+\frac{3t^2}{c^4}.
 \end{aligned}
$$
实际路径的长度至多 $n$，向无穷延长的是数值上界。结合一阶下界，左侧归一化后得到 (3)，因为 $t/(xc)\le1/(hc)$。

## 4　极限系数

记 $U=Q(ht),\ W=Q(2ht)$，此处使用实际质量。令 $b_m=z_{ht/c}$，$\mu(s)=2z_s\phi(z_s)/s$。由 [1032 第 4 节](../1029-1034/1032-growing-sharp.md) 的单对公式，
$$
   \alpha-F=r^2 C_m+O(r^4),\qquad
   \frac{c C_m}{h^2t^2 b_m^2}
     =\mathbb E\left[\frac{cW}{ht}\frac{\mu(W)}{b_m^2}
                             \big(\mu(U)-\mu(W)\big)\right]. \tag{4}
$$
在 $|cU/(ht)-1|,\ |cW/(2ht)-1|\le1/2$ 的事件上，$W/U$ 有界，$U,W$ 均为 $ht/c$ 的固定倍数范围。由 (3) 和 [1010 第 1 节](../1010-1015/1010-deletion-limit.md)，被积函数依概率趋于 $4\log2$，并在该事件上一致有界。因为 $ht/c\to0$，相应的分位数平方趋于无穷。

补事件的概率为 $O(e_m)$。在全域上，$0\le\mu(W)\le\mu(ht)=O(b_m^2)$，这是因为 $\log(c/(ht))\sim(1-\theta-\xi)\log m$。并且
$$
       0\le\mu(U)-\mu(W)\le2\log(W/U)\le2\log(1/(ht))=O(\log m).
$$
由 (3) 的二阶矩及 Cauchy–Schwarz，补事件的期望为 $O(\log m\sqrt{e_m})=o(1)$。于是 (4) 的右侧趋于 $4\log2$。最后，$b_m^2/z_t^2\to1-\theta-\xi$，$\delta/c\to1$，$r^4$ 的余项在 (2) 中可以忽略。由此得到匹配上界。

$\theta>\xi$ 的要求用在 $hc$ 必须趋于无穷。若增长速度相等，(3) 的右端不再保证趋零。不能把当前匹配构造的证明直接延伸至该边界。
