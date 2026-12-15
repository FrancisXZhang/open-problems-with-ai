# 810　交换两个符号，直接比较整个和的偏移

2026-12-15。解析证明草稿，待独立复核。目标是把 [809](809-equal-negative.md) 的条件改为 $T^2\ge C n$，其中 $C$ 为不依赖参数的充分大常数。下文不再要求 $T^2\ge 10^6 n^2$。

## 1　简化的目标

取 [805](805-equal-block.md) 的记号。$N=k+1\ge2$，$N\le n$。记
$$
 Z=Mz+B=\epsilon_0 z+\sum_{l=1}^k\epsilon_l(z+D_l),\qquad H=\sum_{l=1}^k D_l .
$$
以下 $Z$ 为符号加权的和。$f(t)=\mathbb E e^{-(t-V)^2/(2T^2)}$，其中 $V$ 为独立的外部和，满足 [806](806-smooth-signs.md) 的指数矩界 $A=n$。记
$$
 I=\mathbb E[\epsilon_0 f(x-Z)],\qquad P=\mathbb E f(x-Z)>0 .
$$
只要 $T^2\ge 8n,\ z\le x\le 2Nz$，就有
$$
 \boxed{\quad zN I\ \ge\
       \mathbb E[Z f(x-Z)]-\frac{6 n x}{T^2}P .\quad} \tag{1}
$$
这一步无需对 $z$ 加其他限制。

## 2　对称性与符号交换

对任意对称变量 $W$，$g(s)=\mathbb E e^{-(s-W)^2/(2T^2)}$ 满足对 $x,h\ge0$，
$$
 g(x-h)-g(x+h)\le \frac{xh}{T^2}[g(x-h)+g(x+h)] .
$$
事实上把 $g(s)$ 除以 $e^{-s^2/(2T^2)}$ 后，得到 $\cosh(sW/T^2)e^{-W^2/(2T^2)}$ 的期望，随 $|s|$ 不减。因此两个函数值之比至多 $e^{2xh/T^2}$，再用 $\tanh u\le u$ 即得。这里不要求 $g$ 递减。

记 $I_l=\mathbb E[\epsilon_l f(x-Z)]$。给定全部 $D_l$，把 $\epsilon_l$ 以外的符号和 $V$ 归入上述 $W$，取 $h=z+D_l$，得到
$$
 \mathbb E[D_l\epsilon_l f(x-Z)]
 \le (x/T^2)\mathbb E[D_l(z+D_l) f(x-Z)].
$$
再比较 $I_l-I$。只有 $\epsilon_l$ 与 $\epsilon_0$ 相反时有贡献。这两种赋值给出的平移为 $\pm D_l$。把其余随机平移归入 $W$，给定超出量时，差为
$\tfrac12[g(x-D_l)-g(x+D_l)]$。对应的两个值之和乘 $1/4$ 不超过此时 $f(x-Z)$ 的平均，故
$$
 I_l-I\le(2x/T^2)\mathbb E[D_l f(x-Z)] .
$$
于是
$$
 \mathbb E[Z f(x-Z)]\le zN I+
  (3x/T^2)\mathbb E[(zH+\textstyle\sum_l D_l^2) f(x-Z)]. \tag{2}
$$

## 3　保留 $f$ 的矩界

本节使用内部超出量的具体分布。其联合密度正比于
$$
 J_0(D)\prod_{l=1}^k e^{-z D_l-D_l^2/2}\mathbf1_{\{D_l\ge0\}},
$$
其中 $J_0$ 有界非负，对各坐标不增。固定符号和其余坐标，在第 $l$ 个坐标对
$D_l f(x-Z)e^{-zD_l-D_l^2/2}$ 作分部积分。该函数在零和无穷均为零，且非负，故导数乘 $J_0$ 的积分非负。此结论对阶梯权重直接由各段端点求和得到，对一般不增权重可用 Stieltjes 积分。由 806 式 (1) 对绝对导数的界，
$$
 \mathbb E[(zD_l+D_l^2) f(x-Z)]
 \le P+\mathbb E[D_l |x-Z| f(x-Z)]/T^2 .
$$
所有导数均只作用在光滑因子上。由 $|x-Z|\le3Nz+H$ 及 $H^2\le k\sum_l D_l^2$，
$$
 \mathbb E[(zH+\textstyle\sum_l D_l^2)f(x-Z)]
 \le k P+\frac{3n}{T^2}\mathbb E[(zH+\textstyle\sum_l D_l^2)f(x-Z)].
$$
从而左端至多 $2kP$。代回 (2) 即得 (1)。
