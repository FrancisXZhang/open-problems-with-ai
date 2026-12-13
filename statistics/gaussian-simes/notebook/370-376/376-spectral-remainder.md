# 376　固定相关上限也能容许奇异矩阵

2026-12-13。局部证明草稿，待独立复核。将 [375](375-fixed-radius.md) 的独立噪声下界放宽为一个矩阵分解条件。用高阶逐项幂控制一种困难情形，即两个半正定部分的大相关在原矩阵中相互抵消。

## 1　结论

固定 $0<\alpha_*<1,\ 0<\xi<1,\ 0<u\le1,\ C\ge1$。假设相关矩阵 $R$ 可以写成
$$
 R=Q+B,\qquad Q,B\succeq0,\qquad
 \frac{\operatorname{tr}(B^2)}{m^2}\le C m^{-u},\qquad
 \#\{i:B_{ii}<\xi\}\le C m^{1-u}. \tag{1}
$$
则存在只依赖这四个固定参数的 $\eta,c>0$，使对所有 $m\ge2$，当 $\max_{i\ne j}|R_{ij}|\le\eta$ 时，
$$
 \boxed{\qquad
 \alpha-F_R(\alpha)\ge
 c\,\frac{\alpha^2}{(1+\log m)^5}\,
 v,\qquad v=\frac1{m^2}\sum_{i\ne j}R_{ij}^2,\quad 0<\alpha\le\alpha_*.
 \qquad}\tag{2}
$$
这里 $F_R$ 指标准双侧高斯 p 值的 Simes 拒绝概率。$\eta$ 未数值化。允许 $R$ 奇异，未要求 $Q$ 或 $B$ 的非对角项分别满足 $\eta$ 界。

只从 $R$ 检查的一个充分条件是把它的每个特征值 $\lambda$ 截为 $\min(\lambda,m^{1-u})$，在原特征向量下重建 $B$，然后检查最后一个计数条件。因为 $\operatorname{tr}(B^2)\le m^{1-u}\operatorname{tr} B\le m^{2-u}$。若直接假设 $R\succeq\xi I$，取 $B=\xi I$、$u=1$、$C=1$，就回到 375 的结论。

## 2　先假定没有例外行

令 $b=\max(3/4,\sqrt{1-\xi}),\ \lambda_*=(1-b^2)/(1+b^2),\ \rho=u/16$，取
$$
 \gamma=\min(u/8,\lambda_*/4),\qquad
 d=\lambda_*/(8\log(1/\rho)),\qquad k=\lceil d\log m\rceil.
$$
本节 $B_{ii}\ge\xi$ 对每行成立，故 $Q_{ii}\le b^2$。暂取 $\eta\le\min(\rho,e^{-1/(2d)})$，后面可以继续缩小。

逐项乘积保持半正定，因为两 Gram 矩阵的逐项乘积就是两组向量逐个取张量积的 Gram 矩阵。逐项展开 $(Q+B)^{\circ 2k}$，除了 $Q^{\circ 2k}$ 以外每项也均半正定。用全 1 向量作二次型，得到
$$
 \frac1{m^2}\sum_{i,j}|Q_{ij}|^{2k}
 \le\frac1{m^2}\sum_{i,j}|R_{ij}|^{2k}
 \le m^{-1}+\eta^{2k}\le2/m .\tag{3}
$$
对角项保留在这里很重要。故 $|Q_{ij}|>\rho$ 的有序对比例至多
$$
 2m^{-1}\rho^{-2k}\le 2\rho^{-2}m^{-1+\lambda_*/4}.
$$
在这些非对角对上 $c_{ij}=\max(|Q_{ij}|,|R_{ij}|)\le b^2$，$f(c_{ij})\le1-\lambda_*$，$|B_{ij}|\le1$，其中 $f(x)=2x/(1+x)$。所以对 [370 式 (1)](370-continuous-prefix.md) 的 $W$ 贡献至多 $2\rho^{-2}m^{-3\lambda_*/4}$。在其他非对角对上有 $f(c_{ij})\le2\rho$，由 Cauchy 和 (1) 贡献至多
$$
 m^{2\rho}\sqrt{C m^{-u}}=\sqrt C m^{-3u/8}.
$$
合计最终至多 $m^{-\gamma}$。这个估计只在 $m$ 充分大时使用。由 [375 第 2、5 节](375-fixed-radius.md) 的分解版本，将 $\eta$ 再缩小，就得到了没有例外行时的 (2)。同一证明可用任何预先固定的小于 1 的水平上限和常数 $C$。

## 3　删去少量行后再加回

恢复 (1) 的例外。仍取上述 $\gamma$，并令 $p=\gamma/300,\ q=\gamma/100$。对 $v\le m^{-p}$，可直接使用 375 第 2 节的平均很小情形。对 $v>m^{-p},\ \alpha<m^{-q}$，直接使用该篇第 3 节。两段的推导都只依赖对原矩阵的最大相关限制，无须 $W$ 条件。按这两段的要求事先缩小 $\eta$。

其余 $v>m^{-p},\ \alpha\ge m^{-q}$。设例外行数为 $l$，令 $n=m-l,\ \zeta=l/m\le C m^{-u}$。无例外时已证，设 $l>0$。只看剩下的 $n$ 项。主子阵给出相同分解，归一化平方和条件中的常数可取 $4C$，因为 $n\ge m/2$。剩下的非对角平均平方 $v_n$ 至少为 $v-2\zeta\ge v/2$，因为涉及删去行的有序对至多 $2lm$ 个。再次按第 2 节所需的 $\eta$ 取小，使用固定上限 $\alpha_1=(1+\alpha_*)/2$。

令 $w=\sqrt\zeta$。如果在 p 值门槛 $s$ 处整组过线，则剩下部分的计数至少为 $(1-w)ms/\alpha$，或例外部分的计数至少为 $wms/\alpha$。故按并集界，两部分所需水平分别为
$$
 \alpha'=\alpha(1-\zeta)/(1-w)=\alpha(1+w),\qquad
 \alpha''=\alpha\zeta/w=\alpha w .
$$
最终 $\alpha'\le\alpha_1$。例外部分单独的拒绝概率至多为 $\alpha''\sum_{k=1}^l1/k$。事实上，若有排名 $k$ 成功，将每个 p 值按其首次能被计入的档位 $j$ 分配 $1/j$，高于末档者分配零，则总分至少为 1。每档每项的概率为 $\alpha''/l$，故得此界，不需要独立性。于是
$$
 F_R(\alpha)\le
 \alpha+\alpha w(2+\log m)
 -c_1\frac{\alpha^2 v}{2(1+\log m)^5}.
$$
正误差与减项之比为 $O(m^{-u/2+p+q}(1+\log m)^6)=o(1)$，因为 $p+q=\gamma/75<u/2$。这证明了充分大维数的 (2)。其余有限个维数直接用 375 第 4、5 节取共同正上限，毋须删行。

## 4　秩至多 $m^{2/D}+2$ 的例子

固定任意整数 $D\ge3$。取素数 $n>D$，令 $m=n^D$。用有限域 $\mathbb F_n$ 上所有次数小于 $D$ 的多项式 $P$ 标记检验。在实空间 $\mathbb R^{n^2}$ 中按 $(x,y)\in\mathbb F_n^2$ 编号坐标，取单位向量
$$
 s_P(x,y)=n^{-1/2}\mathbf1_{\{y=P(x)\}} .
$$
记其 Gram 矩阵为 $S$。不同多项式之差是非零多项式，至多有 $D-1$ 个根，所以 $0\le S_{PH}\le(D-1)/n$ 对 $P\ne H$ 成立。再把这些检验尽量等分为三组，$a_P$ 取三组分别对应的平面单位向量，夹角两两为 $120^\circ$。定义
$$
 t=(\log m)^{-2/3},\quad Q_{PH}=t\langle a_P,a_H\rangle,\quad
 B=(1-t)S,\qquad R=Q+B .
$$
这里 $H$ 是另一个多项式标签。$B_{PP}=1-t\ge1/2$ 最终成立，且
$$
 \frac{\operatorname{tr}(B^2)}{m^2}\le 1/m+(D-1)^2/n^2\le(1+(D-1)^2)m^{-2/D}.
$$
还可精确核对这个平方和。均匀独立抽两个标签（允许相同），差多项式均匀。在任何两个不同域元素上的取值独立均匀，因为常数项和一次项即可唯一指定这两个取值，其余系数任意。若根数为 $N$，则 $\mathbb E N=1,\ \mathbb E[N(N-1)]=1-1/n$，故
$$
 \operatorname{tr}(B^2)/m^2=(1-t)^2(2-1/n)/n^2 .
$$

所以 (1) 可以取 $u=2/D,\xi=1/2,\ C=1+(D-1)^2$。又最大非对角绝对相关至多 $t+(D-1)/n\to0$，最终低于所得固定 $\eta$，无需知道 $\eta$ 的数值。相关阵的秩至多 $n^2+2=m^{2/D}+2$，而 $(D-1)/n=o(t)$，故对充分大的 $n$，异组相关均为负，同组为正。三组各选一项就有负的相关乘积。

在此例中 $v\sim t^2/2$。因为同组对占比趋于 $1/3$，异组对占比趋于 $2/3$，扣除 $o(t)$ 的残差后两类绝对相关为 $t$ 与 $t/2$。所以 $v=o(\log\log m/\log m)$，并且 $r^3\log m\to0$ 对任何能计入非对角对的门槛 $r$ 成立。因而 [368 第 1 节](../362-369/368-pair-fraction.md) 的相关对和平均平方门槛在这里都不能满足。另有 $t\log m\to\infty$，故 [361](../355-361/361-bounded-moment.md) 的固定指数平均条件也不成立。这里仅比较本项目内的条件。

## 5　复核范围

[有限枚举与有理数检查](../checks/check_poisson_gain.py)及[输出](../results/poisson-gain-checks.txt)核对了泊松点移除、排名计数、有限维展开中的符号及部分参数，还对 $n=5,7,11,13$、$D=3,4$ 核对了根数与平方和。[实代数检查](../poisson-gain.smt2)及[输出](../results/poisson-gain-algebra.txt)核对 24 个局部蕴含。以上均未认证连续高斯积分、凸性比较、渐近一致性或全称结论。
