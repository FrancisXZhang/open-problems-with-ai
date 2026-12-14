# 454　分段转移及总误报率

2026-12-14。解析推导，待独立复核。本篇证明 [448 式 (2)、(3)](448-variable-neighbours.md)。保留 [449](449-median-schedule.md) 至 [453](453-charge-selection.md) 的记号，包括可选的不同截止时间。

## 1　一次转移

令 $U(u)$ 为此前各段的 $A_*$ 均未发生。用 $\beta=\sum_{i\in J}w_i$。对 453 中的 $D_0$，有
$$
 \boxed{\quad
 \Pr(U(u),D_0,\Omega_a,A_*)\le
 \mathbb E\!\left[\mathbf1_{U(u)}\mathbf1_{D_0}
       \frac{B_{J,a}}{l-C_{R,a}}\right]
       +C(\epsilon\beta+a^{-3})/h .
 \quad}\tag{1}
$$
分式只在 $D_0$ 使用。证明说明 [444](../439-447/444-block-transfer.md) 的记录换元在这里的具体用法。

对 453 式 (5) 右边的一个 $i$ 除去 $w_i$，写 $Y_x=V+x a_i$，$x=|Z_i|$。对第 $n$ 档令 $y=T(x)-t_n$，$x_n=z(t_n+y)$。所有限制对整体变号不变，故其贡献至多
$$
 \int_{\mathbb R} e^{-y-(-y)_+/\eta}\,
 \mathbb E_{V,u}\sum_n
 \frac{a_n(Y_{x_n})\mathbf1_{\{Y_{x_n}\in U(u)\cap D_0\cap\Omega_a\}}
                  \mathbf1_{\{i\in J'(t_n,Y_{x_n})\}}}
      {l_0-S_R(t_n,Y_{x_n})}\,dy .
$$
略去未定义的 $x_n$。权重上界来自 $T$ 凸及 $T(x)$ 的指数密度。先在换元前处理 $y<-a/2$ 的部分，因 $e^{t_n}\exp[-R(z(t_n))(z(t_n)-x)_+/\eta]\le\exp(e_0-a/(2\eta))$ 且 $\sum a_n(Y_x)\le1$，贡献至多 $e^{-a}/(\epsilon h)$。

令 $M_0=\mathcal M(V)$，$I_0=1+\log_+(2M_0/h)$。放大每项残差到单位方差可得 $\Pr(M_0>v)\le e/v$。在 $y\ge-a/2$ 上有
$$
 \sum_n a_n(Y_{x_n})\le1+
 C\frac{e_0-a}{a\eta^2} I_0 .\tag{2}
$$
确实记录直接由 $S_I$ 计算，在截断区间内由 [331 第 3 节](../331-339/331-terminal-window.md) 有 $(-\partial_x S_I)_+\le h I_0/(\eta x)$。按 $a_n(Y_{x_n})>0$ 的下标连接相邻记录，下降量在不相交的位置区间上积分，$\log(z(e_0+y)/z(a+y))\le C(e_0-a)/a$。这就给出 (2)，无需对样本决定的 $J'$ 求导。因 $(e_0-a)/a\le C a^{-\gamma/2}\le C P^{-50}$，额外项的期望为 $O(P^{-40})$。由 453 式 (2) 将它除以 $\epsilon h$ 即可，$|y|>P$ 的剩余代价至多 $C e^{-P}/(\epsilon h)$。

## 2　将投影移到起点

另独立抽单位指数 $E$ 与标准正态 $N$，置
$$
 r=b z(a+E)+\sigma N,\qquad x_+=z(e_0+P).
$$
对 $E\le P$、$|N|\le P$ 和 $|y|\le P$，有
$$
 0<r\le z(a-P)\le x_n\le x_+,\qquad
 x_+-r\le C L/\sqrt a,\qquad \log(x_+/r)\le C L/a\le C P^{-25}.
$$
因为 $e_0-a+P+P\sqrt L=o(L)$，$(1-b)z(a)\asymp L/\sqrt a$，$L/a\le a^{-\gamma/4}$。被去掉的随机数例外用 (2) 和分母下界，代价至多 $C e^{-P}/(\epsilon h)$。

若某个 $Y_x$ 在 $r\le x\le x_+$ 满足 $U(u)\cap D_0$，而 $Y_r$ 不满足，按 [432 第 2 节](../428-438/432-reverse-step.md) 的比较，例外概率至多 $C P^{-2}$。对 $D_0$ 直接用凸集截面的晚进入概率 $(x_+-r)\log(2)/x_+$。对 $U(u)$，以前各段的全部得分与 $h$ 取小再取最大，在 $r$ 处最多比在 $x$ 处高出 $C h I_0 P^{-25}/\eta$，因为以前各段也只用了软门槛的和。用公共 $u$ 的密度 $1/(\epsilon h)$ 即得结论。上述估计与早期档数无关。

在剩余位置，若 $Y_r\in\Omega_a$，可以用 453 式 (4)。否则用分母下界 $\epsilon h$。先去掉 (2) 中超过 1 的贡献，剩下所有记录的份额之和至多 1。因此在移去例外之后，对每个固定 $y$，期望内的和的主要部分由下式控制
$$
 \mathbb E_{V,u,E,N}\left[
 \frac{\mathbf1_{\{Y_r\in U(u)\cap D_0\}}}{l-C_{R,a}(Y_r)}
 +\frac{\mathbf1_{\{Y_r\in D_0\cap\Omega_a^c\}}}{\epsilon h}\right].
$$
已将 $E,N$ 扩大到全部取值。对任意偶的非负可测函数 $f$，
$$
 \mathbb E_{V,E,N} f(Y_r)=
 \mathbb E[f(Y)e^a\Pr(|bZ_i+\sigma N'|\ge z(a)\mid Y)]
$$
由标准正态回归和正负两尾的对称性得到，$N'$ 为额外独立标准正态。按 $w_i$ 对 $i\in J$ 求和，第一项得到 (1) 中的期望，第二项由 452 式 (2) 至多 $C k a^{-4}/(\epsilon h)$。核的总质量为 $1/(1-\eta)$，将此系数换为 1 的代价至多 $C\beta\eta/(\epsilon h)$，因 $\mathbb E B_{J,a}=\beta$。用 $k\le h\le P$、$\eta=\epsilon^2$、$P/\epsilon\le a$ 合并，即得 (1)。

## 3　合并各段

取 $\nu=1/2-\theta-\gamma/2>0$，$a_j=(A^\nu+v_0+j)^{1/\nu}$，$v_0\in[0,1)$。段长与 $a_j^{1/2+\theta+\gamma/2}$ 同阶。按 [445 第 1 节](../439-447/445-neighbour-bound.md)，删去 $T_i$ 离分点小于 $\Delta(T_i)$ 的项，平均后可固定 $v_0$ 使删去总质量至多 $C A^{-\gamma/4}\le C P^{-25}$。每段用 $J_j$ 表示在这段结束的保留项，$R_j$ 表示以后各批的并，$I_j=J_j\cup R_j$。从第 0 段到最后一个非空批都列入。450 的时间条件成立，且 $a_0\le2A$。

取原样本上 $H$ 首次达到 $h$ 的时间 $\tau$。如 445 第 2 节，早于 $a_0$ 的过线概率至多 $C e^{-5A}$，因为 $v\le e^{-10A}$。删去项的任意时刻总分超过 $\epsilon h/3$ 的概率乘 $h$ 为 $O(P^{-25}/\epsilon)$。已结束项分两类。

* 若 $T_i=T_i^0$，在 $\tau\ge T_i+\Delta(T_i)$ 时，449 式 (2) 内的随机变量控制该项未乘权重的贡献，因为此前一直未过线。用该式取 $D=4$ 并按权重相加。总分超过 $\epsilon h/3$ 的概率乘 $h$ 为 $O(A^{-4}/\epsilon)$。
* 若 $T_i=V_i<T_i^0$，在 $\tau$ 时用 449 式 (3)、(4)，总分超过 $\epsilon h/3$ 的概率乘 $h$ 至多 $hP^{-3}+3eP^{-3}/\epsilon$。

在例外以外，$\tau$ 必在某一段，第 $j$ 段对应的 $H_{I_j}(\tau)\ge (1-\epsilon)h$。故该段左网格点的软得分至少 $e^{-1/P}(1-\epsilon)h$。对所有允许的 $u$，该段的 $A_j$ 成立。

## 4　从概率替换到上界

每段先检查 $C_{I_j,a_j}\ge k$，再检查 $A_j$。倒序把 $A_j$ 换成独立均匀数 $v_j$ 决定的拒绝
$$
 v_j\le p_j^*=\frac{C_{J_j,a_j}}{l-C_{R_j,a_j}}
$$
只在第一项未触发时使用。给定 $v_j$，继续的附加条件为
$C_{J_j,a_j}+v_j C_{R_j,a_j}<v_j l$，是中心对称开凸集。每次替换时将 $K$、所有第一项未触发以及以后已替换段继续的条件相交，恰给 (1) 所需的 $D_0$。以前各段的 $A_i$ 都未发生给出 $U(u)$。由 $B_{J_j,a_j}\le C_{J_j,a_j}$，拒绝概率因替换而减少的总量乘 $h$ 至多
$$
 C\sum_j\left(\epsilon w(J_j)+a_j^{-3}+h a_j^{-4}\right)=O(\epsilon).
$$
最后一项来自原位置的 $\Omega_{a_j}^c$，所用分点间距至少为 1。

从前往后的积分与 445 第 4 节相同。起点的 $a$ 和 $b(a)=\sqrt{1-L/a}$ 随分点增加，故每次在继续区域上更新的积分不增加。对每段，
$$
 k p_j^*+(1-p_j^*)B_{R_j,a_j}
 \le B_{I_j,a_j}+(C_{J_j,a_j}-B_{J_j,a_j})
             +p_j^*(C_{R_j,a_j}-B_{R_j,a_j}).
$$
当前批的延长误差按各批质量求和，余下补差只在拒绝时计入且可在 $k$ 截断。由 442 式 (1) 及 $\Pr(\mathcal M>hP^{1/2})\le e/(hP^{1/2})$，总期望误差为 $O(P^{-1/2})$。故替换后在 $K$ 内的拒绝概率乘 $k$ 至多 $\Pr(K)+O(\epsilon)$。因 $h/k=1+O(\epsilon)$，得到 448 式 (3)。取全空间，对 $h<1+10\epsilon$ 用概率上界 1，对 $h>P$ 用 [200 式 (1)](../182-216/200-constants.md)，即得 448 式 (2)。
