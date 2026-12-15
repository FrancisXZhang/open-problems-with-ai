# 1209　两个奇异值不同时保留两个旋转角

2026-12-15。解析推导，待独立复核。四个等权检验，两对各自独立，组间矩阵为 $C$。接受事件、概率 $A(C)$ 以及 Hermite 多项式的约定见 [1201](../1196-1205/1201-pairs-modes.md)。当 $C\ne0$ 时，经每组内单个变量反号，可写
$$
      C=\rho R_\theta D_x R_\varphi^\top,\quad
      D_x=\operatorname{diag}(1,x),\quad 0<\rho\le1,\quad 0\le x\le1.
$$
$R$ 表示旋转，第二奇异值为 $\rho x$。反号不改变检验。本文给出对两个角度和比值 $x$ 同时有效的下界。

## 1　一个非负矩阵

沿用 [1206 式 (1) 至 (3)](../1206-1208/1206-pair-angles.md) 的正交基 $P_{h,l}$，$0\le l\le\lfloor h/2\rfloor$。在总阶 $2h$ 上写
$$
 X_{il}=d_{hli}/\sqrt{b_i b_{h-i}},\qquad
 M_{lk}=B_{hl}^\top Q B_{hk},\qquad
 W_{lk}(x)=\sum_{i=0}^h X_{il} X_{ik} x^{2i}.
$$
$X$ 是从圆坐标不变基到归一化偶次单项式的坐标矩阵，$X_{il}=X_{h-i,l}$。$M$ 是接受指示在独立模型中的系数矩阵，交换两组不影响事件，故它对称。$W$ 是 $D_x$ 在两端都投到不变空间后的矩阵。由于 $X$ 的对称性，写成 $x^{2(h-i)}$ 也一样。

令 $T_{lk}(\theta,\varphi,x)$ 为将 $D_x$ 换成 $R_\theta D_x R_\varphi^\top$ 后的矩阵元。由生成函数取系数，协方差为 $C$ 的传递矩阵在第 $2h$ 阶就是 $C$ 的第 $2h$ 次对称张量幂，见 [1201 第 3 节](../1196-1205/1201-pairs-modes.md)。此表示保持乘法，旋转先后对应于两端旋转各自的基向量。于是这一层对 $A(C)-A(0)$ 的贡献为 $\rho^{2h}\langle M,T\rangle_F$。

在归一化的复圆坐标单项式基中，$D_x$ 的代换为
$$
 z_+\mapsto \tfrac{1+x}{2}z_++\tfrac{1-x}{2}z_-,\qquad
 z_-\mapsto \tfrac{1-x}{2}z_++\tfrac{1+x}{2}z_-.
$$
所有展开系数非负，归一化只乘正数。$P_{h,l}$ 为频率 $4l,-4l$ 两个基向量的等权正和，$l=0$ 时只有一项。旋转给它们乘上互为共轭的相位。取内积再取实部，$T_{lk}$ 是若干 $\cos(4(\pm l\theta\pm k\varphi))$ 的非负线性组合，其权重和恰是 $W_{lk}$。所以
$$
 \begin{gathered}
    W_{lk}\ge0,\quad |T_{lk}|\le W_{lk},\qquad T_{00}=W_{00},\\
    T_{01}=W_{01}\cos(4\varphi),\qquad T_{10}=W_{01}\cos(4\theta).
 \end{gathered}                                                        \tag{1}
$$
后两式只在 $h\ge2$ 使用。$W$ 的非负性只保证函数值非负，单项式系数仍可为负。

## 2　跨阶共用一个参数

写 $u=(\cos(4\theta)+\cos(4\varphi))/2$。对每一层定义
$$
 E_{00}(u)=M_{00},\qquad E_{01}(u)=u M_{01},\qquad
 E_{lk}(u)=-|M_{lk}|\quad\text{其余 }l\le k.
$$
由 (1)，$\langle M,T\rangle_F$ 至少是
$\sum_{l\le k}(2-\mathbf1_{\{l=k\}}) W_{lk}(x) E_{lk}(u)$。因各层的 $u$ 相同，可在加总之后才取 $u=\pm1$ 两端中较小者。这允许 $M_{01}$ 在不同层间抵消。

取 $0<\rho^2\le q<1$，$s=\rho^2/q,\ v=x^2$。选整数 $2\le H\le N$。对 $\eta=\pm1$ 和 $1\le h\le H$，令
$$
  a_{hi}(\eta)=
       \sum_{l\le k}(2-\mathbf1_{\{l=k\}})X_{il}X_{ik}\,q^{h-1} E_{lk}(\eta)
         \quad(0\le i\le h).
$$
把 $i>h$ 的系数补零。在算 $a$ 之前，可将 $q^{h-1}E_{lk}(\eta)$ 换成任意已证下界。理由是这一步在函数上乘的是非负的 $W_{lk}$。展开之后也可将各 $a_{hi}$ 换成下界，此时乘的是非负的 $v^i$。用同一个记号表示经过这些放宽的系数。

定义矩形和下界及后续层的代价
$$
 \begin{aligned}
 D_j &= \min_{\eta=\pm1,\ 0\le t\le j}
                 \sum_{h=1}^j\sum_{i=0}^{t}a_{hi}(\eta),\\
 L &=\sum_{h=H+1}^N q^{h-1}\sqrt6\,\|M^{(h)}\|_F+
                     q^N\sqrt{6\alpha(1-\alpha)} .
 \end{aligned}
$$
这里 $M^{(h)}$ 是本篇第一节的 $M$。由 [1201 第 1 节](../1196-1205/1201-pairs-modes.md)，独立模型下的接受指示分成六个乘积，因此每层矩阵秩至多为 6。$T$ 为压缩后的算子，算子范数至多 1。矩阵内积绝对值至多为 $M$ 的奇异值之和，至多为 $\sqrt6\|M\|_F$。末尾使用 1201 式 (2)。

对固定 $\eta,j$，关于 $v$ 的前 $j$ 层之和是各个系数前缀和的凸组合，权重为 $(1-v)v^t$ 及最后的 $v^j$，故至少为 $D_j$。再对 $s$ 作一次分部求和。后续层的代价至多 $s^H L\le s^{H-1}L$。得到
$$
 \boxed{\quad
 \frac{A(C)-A(0)}{\rho^2}
  \ge (1-s)\sum_{j=1}^{H-1}s^{j-1} D_j+s^{H-1}(D_H-L)
  \ge \min(D_1,\dots,D_{H-1},D_H-L).\quad}                             \tag{2}
$$
[1210](1210-mixed-certificate.md) 对 $q=(49/50)^2$ 验证这个量严格为正。此处没有在 $x$ 或角度上取有限网格。
