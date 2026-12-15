# 820　有符号的六个排列与三维高斯密度

2026-12-15。解析证明草稿，待独立复核。记 $R$ 为三阶相关矩阵，$M=\max_{i<j}|R_{ij}|$。本篇证明 [818 式 (2)](818-pooled-triples.md) 所需的一项逐点不等式。令
$$
 0<M\le10^{-3},\qquad x\ge q>0,\qquad
 0\le t\le q,\qquad Mxq\ge0.99,\qquad Mx/q\le0.024.
$$
取所有六个排列 $(i,j,k)$ 以及四种符号 $(\epsilon,\delta)$，按密度 $f_{ijk}(x,\epsilon q,\delta t)$ 给这 24 个选择加权并归一化，以 $\mathbb E_f$ 记平均。则
$$
 \boxed{\quad \mathbb E_f[\epsilon R_{ij}]>0.007 M,\qquad \mathbb E_f[\epsilon R_{ij}]>0.029 M\quad(t=q) .\quad} \tag{1}
$$
这一步只对合计后的有向项取正号。符号选择在 $t=0$ 时重复也无妨。

## 1　交换两个位置

对每种选择，将坐标按排列重排并按 $1,\epsilon,\delta$ 翻转符号。令
$$
 A=\epsilon R_{ij},\qquad B=\delta R_{ik},\qquad C=\epsilon\delta R_{jk}
$$
分别为位置 $12,13,23$ 的相关，$\Delta=\det R$。用变换后的相关阵在正坐标 $(x,q,t)$ 处计算密度。交换位置 2 和 3 前后的对数密度之差为
$$
 \frac{(q-t)(A-B)}{\Delta}
 \left[x(1+C)-\frac{q+t}{2}(A+B)\right]. \tag{2}
$$
直接将逆矩阵的对角元 $(1-C^2,1-B^2,1-A^2)/\Delta$ 和非对角元
$(BC-A, AC-B, AB-C)/\Delta$ 代入二次型即得。方括号至少为 $x(1-3M)>0$。因此把每个选择与交换后的选择配对，得 $\mathbb E_f A\ge\mathbb E_f B$。

同样，交换位置 1 和 3，必要时同时翻转三项使首位符号为正，这在 24 个选择中仍是对合。对数密度之差为
$$
 \frac{(x-t)(A-C)}{\Delta}
 \left[q(1+B)-\frac{x+t}{2}(A+C)\right].
$$
方括号至少为 $q(1-M)-2Mx>0$，故 $\mathbb E_f A\ge\mathbb E_f C$。综上
$$
 3\mathbb E_f A\ \ge\
 \mathbb E_f\left[A+\frac tq B+\frac tx C\right] \tag{3}
$$
在 $\mathbb E_f A\ge0$ 时成立。下文先证明右端严格为正，便也推出 $\mathbb E_f A>0$。

## 2　有符号平均的大小

写 $P$ 为各选择变换后的逆矩阵，$\mu=Mxq$。以 24 个选择的均匀分布为基准，密度权重正比于
$$
 e^{\mu S-D},\qquad
 S=-\frac1M\left(P_{12}+\frac tq P_{13}+\frac tx P_{23}\right),\qquad
 D=\frac12\sum_{h=1}^3(P_{hh}-1)v_h^2,\quad v=(x,q,t).
$$
由 $\Delta=1-A^2-B^2-C^2+2ABC$ 以及 [819 第 4 节](819-triple-center.md) 得
$$
 |P_{12}+A|\le 2M^2,\qquad
 0\le D\le \tfrac32 M^2(x^2+2q^2)\le0.039\mu ,
$$
其中 $P_{hh}-1\le 2M^2/(1-M-2M^2)\le3M^2$，且 $\tfrac32 M(x/q+2q/x)\le\tfrac32(0.024+0.002)$。其余两个非对角元同理。故 $|S|\le3.01$。记均匀平均为 $E_0$。由符号正交性，$E_0 S=0$，且
$$
 E_0 S^2\ge E_0 P_{12}^2/M^2
 \ge (1-2M)^2/3>0.33 .
$$
最后一步用绝对值最大的相关被放到第一个位置对的概率至少为 $1/3$。

若 $t=q$，前两个非对角元在平方中贡献相等，故 $E_0 S^2>0.66$。

当 $u\ge-3$ 时有 $e^u\ge1+u+2u^2/9$，因为二阶余项除以 $u^2$ 等于 $\int_0^1(1-s)e^{su}\,ds$，在 $u=-3$ 时大于 $2/9$。取 $\mu_0=0.99$，有 $\mu_0 S>-3$，故
$$
 E_0 e^{\mu_0 S}>1.071,\qquad
 E_0 e^{\mu_0 S}>1.143\quad(t=q).
$$
由对数矩母函数的凸性和 $\mu\ge\mu_0$，
$$
 \frac1\mu\log E_0 e^{\mu S}
 \ \ge\ \frac1{\mu_0}\log E_0 e^{\mu_0 S}
 \ >\ \begin{cases}
 0.134 & t=q,\\
 0.069 & 0\le t<q .
 \end{cases}
$$
末步用 $\log(1+h)\ge h-h^2/2$，$h\ge0$。

由 Jensen 不等式，$\mathbb E_f(\mu S-D)\ge\log E_0 e^{\mu S-D}$，只需在加权概率下对 $e^{-(\mu S-D)}$ 使用凸性。故
$$
 \frac1M\mathbb E_f\left[A+\frac tq B+\frac tx C\right]
 \ge\mathbb E_f S-6M
 \ge \frac1\mu\log E_0 e^{\mu S}-0.039-6M .
$$
右边严格大于 $0.069-0.039-0.006=0.024$。若 $t=q$，则严格大于 $0.134-0.039-0.006=0.089$。结合第 1 节得 (1)。
