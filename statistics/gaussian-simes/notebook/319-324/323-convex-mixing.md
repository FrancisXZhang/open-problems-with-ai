# 323　用两个未过线集合的凸组合提高水平上限

2026-12-13。局部证明草稿，待独立复核。[320](320-close-times.md) 用两个事件的并估计损失，要求 $h\ge4$。这里对两个未过线集合用高斯测度的对数凹性，允许 $h$ 逼近 1。代价是提高起始门槛，收紧共同因素条件。

## 1　条件极大不等式

沿用 [319](319-thin-noise.md) 与 320 的记号。取
$$
 0<\kappa\le1/2,\quad h\ge1/(1-\kappa),\quad
 0<\delta\le1/4,\quad b=1-\delta,\quad \sigma^2=1-b^2,\quad
 r=\frac{\sigma^2}{2b^2},\quad
 a^2=\frac8{3\delta}\log\frac8{\delta\kappa^2}.
$$
本篇始终用这个新的 $a$。令 $Y$ 为标准高斯向量，$\|v_i\|\le b$，$w_i>0$ 合计 1，$u_i=v_i/b$。取独立标准正态 $N$，$X_i=\langle u_i,Y\rangle+\sqrt{1-\|u_i\|^2}N$。设
$$
 D=\left\|\sum_i w_i v_i v_i^\top\right\|_{\rm op}
 \le\kappa^2G(a)^2/a^4 . \tag{1}
$$
用 319 的切线函数 $C_t$，$M_t=\sum_i w_i\mathbb E[C_t(X_i)\mid Y]$，
$f_t=(\sigma t)^{-3}e^{-rt^2}$，$e_t=0.04 f_t$。记
$$
 E_s=\{\exists t\in[a,s]:M_t\ge h-e_t\},\qquad K_s=E_s^c.
$$
则对每个有限 $s\ge a$，
$$
 \boxed{\quad h\Pr(E_\infty)+e_s\Pr(E_s)\le1 .\quad}\tag{2}
$$
其中 $E_\infty$ 为所有有限 $s$ 的事件之并。实际人数的结论另见 [324](324-both-limits.md)。

## 2　带参数的截面下界

$a>6,\ \delta a^2>9,\ \sigma^2a^2>16$ 仍成立。由 $r\ge\delta$ 得
$f_t\le e^{-\delta a^2}\le(\delta\kappa^2/8)^{8/3}<0.01\kappa$。
沿用 $D_t=\mathbb E C_t(X_i)-1$，$l_t=(h-1)/(h-1-0.5f_t)$，$U_t=1+l_t(C_t-1-D_t)$，$k_t=-\dot l_t/l_t$，但改取
$$
 d_t=\frac{2e^{-rt^2}}{\kappa\sigma t^2},\quad A=\frac5{\kappa\delta^2},\quad
 p=1-\kappa/4 .
$$
因 $h-1\ge\kappa$，有 $h-1-0.5 f_t>0.99\kappa$，$l_t\le1.01$，$D_t\le0.40 f_t<0.004\kappa$。由 319 第 1 节的导数界，
$$
 \frac{-\dot D_t+k_t(1+D_t)}{e^{-rt^2}/(\sigma t^2)}
 \le0.5+\frac{0.5(1.004)}{0.99\kappa}\left(\frac{16}{9}+\frac3{16}\right)
 \le 2/\kappa .
$$
另有 $k_t\le(0.5 f_t/(0.99\kappa))(2rt+3/t)<t$，所以尾部导数的符号论证仍成立。319 式 (2) 及未过线负下界不变。

设 $q$ 偶且在正半轴不减，值在 $[0,1]$，$1-q$ 对数凹，$\mathbb E q(X_i)\le1-0.9\kappa$。则
$$
 \mathbb E[\dot U_t(X_i)q(X_i)]
 \ge d_t\{A\mathbf1_{\{q(t)\ge p\}}-(A+1.01)\mathbf1_{\{q(bt)>p\}}\}. \tag{3}
$$
为核对，取 $x=(2b-1)t$，$y=bt$。在 $q(y)\le p$ 时，[314 式 (3)](../313-318/314-log-slices.md) 的增量系数至少为
$$
 \frac{\kappa}{4}\log(4/\kappa)(1-x/y)\ge\kappa\delta/2 .
$$
319 式 (3) 中的 $P_t$ 与 $h$ 无关。故
$$
 \frac{\kappa\delta P_t}{2d_t}
 \ge0.035\kappa^2\delta t^2 e^{3\delta t^2/4}
 >\frac{20}{\kappa^2\delta^2}.
$$
如 319 第 2、3 节，尾积分 $H_t(t)>0$，故 $z>t$ 时也非负。若 $q(y)\le p$ 则左端非负，若同时 $q(t)\ge p$ 则 $q(t)-q(0)\ge0.65\kappa$，且 $(20/(\kappa^2\delta^2)-1)0.65\kappa>A$。若 $q(y)>p$，用 $-1.01d_t$ 的下界。得到 (3)。

## 3　初始条件

令 $Y_0\sim N(0,I-u_i u_i^\top)$，$q_{i,s}(z)=\Pr(Y_0+zu_i\notin K_s)$。如 320 第 2 节，由未修正的比较得
$$
 \mathbb E q_{i,s}(X_i)
 \le\frac{1+0.004\kappa}{h-0.01\kappa}\le1-0.9\kappa .
$$
取 $s_0^2=a^2+\kappa\delta/4$。对 $s^2-v^2\in[0,\kappa\delta/4]$，$v\ge a$，320 式 (4) 给出
$$
 G(s)/G(v)\ge1-0.13\kappa\delta,\qquad bs/v\le1-0.99\delta .\tag{4}
$$
若 $a\le s\le s_0$，用 (1) 和 320 第 3 节的 Lipschitz 界得到
$\mathbb E M_a(Y_0+bsu_i)\le1+0.004\kappa+\kappa\phi(0)s/(\sigma a^2)\le1+0.12\kappa$。因此
$$
 q_{i,s}(bs)\le\frac{1+0.12\kappa}{(1-0.13\kappa\delta)(h-0.01\kappa)}<p .
$$

## 4　两个集合的凸组合

若 $s\ge s_0$，令 $v=\sqrt{s^2-\kappa\delta/4}$，$\theta=bs/v$。我们证明
$$
 q_{i,s}(bs)>p\qquad\Longrightarrow\qquad q_{i,v}(v)>p .\tag{5}
$$
设 $\mu$ 为 $Y_0$ 的分布。取
$$
 P=\{y:y+v u_i\in K_v\},\quad
 Q=\{y:\sup_{a\le t\le v}M_t(y)<(1-\kappa/2)h\},\quad
 T=\{y:y+bsu_i\in K_s\}.
$$
这三个集合均为开凸集。由 [315 式 (2)](../313-318/315-shift-transfer.md) 的未修正比较，各输入方差至多 1，
$$
 \mu(Q)\ge1-\frac{1+0.004\kappa}{(1-\kappa/2)h}\ge\kappa/4 .
$$
若 $y_1\in P,\ y_2\in Q$，令 $z=\theta(y_1+vu_i)+(1-\theta)y_2$。由 $y_2\in K_v$，有 $z\in K_v$。在时刻 $v$ 还有
$$
 M_v(z)\le h-e_v-(1-\theta)(\kappa h/2-e_v)
 <(1-0.13\kappa\delta)(h-e_v).
$$
由 $G(t)M_t(z)$ 不增和 (4)，之后直到 $s$ 也未过线。因为 $z=\theta y_1+(1-\theta)y_2+bsu_i$，得到
$$
 \theta P+(1-\theta)Q\subseteq T,\qquad
 \mu(T)\ge\mu(P)^\theta\mu(Q)^{1-\theta} . \tag{6}
$$
第二式用高斯测度对数凹性，即前文使用的 Prékopa 定理作用于凸集截面。具体地，给 $P,Q$ 分别加上最后一维坐标 1 和 0，取两层的凸包，再在每一层积分高斯密度。退化时在支撑子空间内作同一构造。若 $\mu(P)\ge\kappa/4$，则 $\mu(T)\ge\kappa/4$。取逆否命题即为 (5)。此处允许两个点 $y_1,y_2$ 不同，避免要求两个小概率集合有大的交集。

## 5　收尾

将 (3) 用于 $q=q_{i,t}$，由第 3 节及 (5)，负项的指示在 $s_0$ 以前为零，之后至多为较早时刻 $v$ 的正项指示。代换有
$$
 \frac{d_s}{d_v}\frac{ds}{dv}
 =(v/s)^3 e^{-r\kappa\delta/4}\le e^{-\kappa\delta^2/4},
 \qquad A\kappa\delta^2/4=1.25>1.01 .
$$
故在所有有限区间 $[a,S]$ 上，逐个 $i$ 的积分均非负。按 320 第 5 节的逐路径积分和终点极限得到 (2)。
