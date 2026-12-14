# 665　最小元上整组权重的二阶必要条件

2026-12-14。条件定理，证明草稿待独立复核。固定 [650 第 2 节](../650-652/650-one-point-increment.md) 的全局斜率最小元。若猜想存在有限严格反例，则有这样的 $(A,c,\mu)$，且 $A,c>0,\ \nu=\nu_\mu$。本篇不要求 $\mu$ 有任何原子。

## 1　一个在确定原表上计算的二次型

给定 $\nu$，令 $\delta$ 为 $[0,1]$ 上的有限有符号测度，$F(t)=\delta([0,t])$。定义
$$
 \mathcal A_\nu(F,F)=\int F(t)^2\,d\Lambda_\nu(t)
    +\frac12\iint\left(D_\nu(p,q)-L_\nu(p,q)\right)\,d\delta(p)d\delta(q)
    \quad\text{当 }F(1)=0. \tag{1}
$$
$D_\nu,L_\nu$ 是 [659 第 1 节](659-joint-variation.md) 在位置 $p,q$ 的积分，给定 $\nu$ 后只对辅助运动取期望。$\Lambda_\nu$ 见 [655](655-gaussian-boundary.md)。以下 $\delta$ 可依赖数据，但不使用辅助运动。在本篇各结论中，积分对总变差绝对收敛并且外层期望有限。理由是对 $|\delta|$ 只须用非负测度之和放大，再应用 [664 式 (1)](664-distributed-variation.md)、[657 式 (1)](657-two-margins.md) 和 [654 式 (1)](654-conditional-boundary.md) 的指数界。具体地，若 $\mathbb E[|\delta|\mid\nu]\le C\nu$，总变差有常数上界，则两位置所需的 $1/\sqrt{pq}$ 用 $(1/p+1/q)/2$ 放大即可，指数因子保留。

## 2　重新分配原有方向的参数

任取 $\mu$ 上有界实函数 $f$，$\int f\,d\mu=0$。定义
$$
 \delta_f([0,t])=F_f(t)=\int f(x) R_x(t)\,d\mu(x),\qquad
 R_x(t)=\Pr(P_x\le t\mid Y).
$$
则
$$
 \boxed{\qquad \mathbb E\mathcal A_\nu(F_f,F_f)\ge0.\qquad} \tag{2}
$$
可将 $f$ 除以正数使 $|f|\le1$。取 $\eta_\pm=\nu\pm\delta_f$，它们来自方向分布 $(1\pm f)\mu$。两者均满足 [664 式 (1)](664-distributed-variation.md)。将原表总高度降至 $A-h$，即 $\beta=1-h/A$，然后分别增加高度 $h$ 的 $\eta_+,\eta_-$ 及 $\nu$。前两份终表都是合法高斯模型，且总高度仍为 $A$，故两者的 $\Psi$ 之和减去两倍第三份非负。

按 [664 式 (2)](664-distributed-variation.md) 展开，常数与关于新增分布线性的各项都消去，包括按实际 $\beta$ 计算的一次项。剩余的二次项恰为 $2h^2\mathbb E\mathcal A_\nu(F_f,F_f)$。除以 $2h^2$ 并取极限得到 (2)。特别地对任意有限个这样的 $f$，按极化得到的实对称矩阵必须半正定，因为 (2) 允许所有实线性组合。

## 3　把私有噪声的一部分改为共同噪声

将公共正态 $Y$ 扩展为 $(Y,Y')$，$Y'$ 是新的独立正态序列。给定方向 $x$，按确定的条件分布抽一个向量 $v$，满足 $\|v\|^2\le1-\|x\|^2$。令 $\eta$ 为给定 $(Y,Y')$ 后
$$
 G\left(\left|\langle x,Y\rangle+\langle v,Y'\rangle+
       \sqrt{1-\|x\|^2-\|v\|^2}\,N\right|\right)
$$
的条件分布，其中 $x\sim\mu$，$N$ 独立标准正态，$(x,v)$ 与全部正态独立。令 $F(t)=\eta([0,t])-\nu([0,t])$。则同样有
$$
 \boxed{\qquad\mathbb E\mathcal A_\nu(F,F)\ge0 .\qquad} \tag{3}
$$
事实上给定 $Y$，对 $Y'$ 平均恰得 $\mathbb E[\eta\mid Y]=\nu$。且 $\eta$ 本身来自合法的扩展方向测度。按第 2 节同时减少原高度、增加 $\eta$ 或 $\nu$，前者的值至少为后者。一次项因条件平均相同而消去。二次项交叉部分也因 $\mathbb E[\eta-\nu\mid\nu]=0$ 消去，除以 $h^2$ 后即得 (3)。此处只用了正向扰动，实际并没有从某个不带质量的指定位置减去参数。

更一般地，在第 2 节的两份方向分布上分别实施这种扩展。两份新增测度的条件平均之和仍为 $2\nu$，同一证明给出两个期望二次型之和非负。未得到任意单份有符号扰动的结论。

## 4　不能省略的限制

(2) 和 (3) 针对的是所有数据取平均后的必要条件。它们没有证明在每个固定 $\nu$ 上二次型都非负，也不允许给定一份高斯样本后再选择方向权重。若要从一个负值推出矛盾，必须说明取负值的扰动确实由允许的方向分布或其扩展共同实现。
