# 122　给定公共平移后的高斯系数，分开奇部和偶部

2026-12-13。证明草稿。沿用 [121](121-sparse-conditioning.md) 的表示 $X_i=Y_i+\sqrt{d_i}T_i$ 和全部符号。给定 $Y$ 后，$T$ 的协方差 $P$ 允许使用 [91 第 2 节](../051-100/91-count-explicit.md) 的高斯乘积界，沿 $P_u=I+u(P-I)$ 亦然。以下所有条件期望都是对 $T$ 取。

## 1　结论

存在只依赖预先固定参数的 $\eta_0>0$，使在
$$
\mathcal E=\{\overline D\le\eta_0,\ H\le1\}
$$
上，对于每个 103 的分拆，若 $k=\sum_j k_j\ge2,\ d=\sum_j j k_j$，则
$$
\boxed{
q^d|E[P_{\boldsymbol k}(X)\mid Y]|
\le e^{C\sqrt d\log(2+d)}(\mu+\overline D+H^2).
}\tag{1}
$$
$k=1$ 时不主张这个界，它的条件系数恰为 121 的 $M_j$。$d$ 表示总次数的一半，勿与 121 里的方差 $d_i$ 混淆。

## 2　乘积范数的余量

取 $k_0=m-k,\ |z_j|=\sqrt{k_j/m}$，对 $j=0$ 也取同一约定。各位置的生成多项式为
$$
F_i(x)=z_0+\sum_{j\ge1} z_j q^j h_{2j}(Y_i+\sqrt{d_i}\,x).
$$
令 $F_i=A_i+O_i$ 为关于 $x$ 的偶部和奇部，$E_x A_i=z_0+\xi_i$。定义基准偶多项式 $F_*(x)=z_0+\sum_{j\ge1} z_j q^j h_{2j}(x)$。则
$$
\begin{split}
\sum_{p=0}^2\|(F_i-F_*)^{(p)}\|_2^2&\le(k/m) D_i,\qquad
\|A_i'\|_2^2+\|A_i''\|_2^2\le C(k/m)(1+D_i),\\
\sum_i(|\xi_i|^2+\|O_i\|_2^2)&\le k\overline D,\qquad
\left|\sum_i\xi_i\right|\le\sqrt k\, H .
\end{split}\tag{2}
$$
第一式用 Cauchy 不等式，$\sum_{j\ge1}|z_j|^2=k/m$ 且 $q<b$。基准的一、二阶导数平方范数由 $C_q k/m$ 控制，因为 $j^2 q^{2j}$ 有界。最后一式用 $M_j$ 的定义。对平方范数整体用三角不等式及 $\|F_*-z_0\|_2\le q\sqrt{k/m}$，
$$
\sum_i\|F_i\|_2^2\le
m-k+2\sqrt k H+k(q+\sqrt{\overline D})^2 .
$$
因此可固定小的 $\eta_0,\gamma>0$，使在 $\mathcal E$ 上
$$
\sum_i\|A_i\|_2^2\le\sum_i\|F_i\|_2^2
\le m-2\gamma k+2\sqrt k\le m+C.\tag{3}
$$
凡有一组单变量因子的二阶范数平方和不超过 $m+C'$，对其乘积用高斯乘积界和 $\log t\le(t^2-1)/2$，绝对期望至多 $e^{C'/2}$。删去至多两个因子仍至多 $e^{(C'+2)/2}$。零因子直接处理。

## 3　奇部至少成对出现

令 $L(v)=E_{P}\prod_i(A_i(T_i)+v O_i(T_i))$。同时翻转全部 $T_i$，得到 $L$ 为偶多项式。若 $\overline D=0$ 可直接忽略奇部。否则在 $|v|=\sqrt{\gamma/\overline D}$ 上，因偶部与奇部正交，二阶范数平方和由 (2)、(3) 至多 $m-\gamma k+2\sqrt k\le m+C$。取 $\eta_0\le\gamma/4$，半径至少为 2，Cauchy 系数界及几何求和给出
$$
|L(1)-L(0)|\le C\overline D .\tag{4}
$$
这里利用的仅是给定平移后残差的整体翻号，不假设残差分别翻号不变。

## 4　非相同偶函数的高斯乘积

令 $B=P-I$，$B_{ii}=0$，$\sum_{i,l}B_{il}^2\le C m\mu$，每行平方和至多 1，因为 $0\preceq P\preceq2I$。比较 $P_u=I+uB$ 下的 $\prod_i A_i(T_i)$。每个 $A_i'$ 是奇多项式，取偶多项式 $g_i$ 满足
$$
xg_i(x)-g_i'(x)=A_i'(x),\qquad \|g_i\|_2\le\|A_i'\|_2 .
$$
具体为将 $A_i'$ 中 $h_j$ 换成 $h_{j-1}/\sqrt j$。按 [103 第 3 节](103-symmetric-hermite.md) 的分部积分，乘积期望的 $u$ 导数为
$$
\begin{aligned}
&\frac u2\sum_{i\ne l}B_{il}^2 E_{P_u}
 \left[g_i(T_i) A_l''(T_l)\prod_{j\ne i,l}A_j(T_j)\right]\\
&\quad+u\sum_i [v^2]E_{P_u}\left[g_i(T_i)
\prod_{l\ne i}\{A_l(T_l)+v B_{il} A_l'(T_l)\}\right].
\end{aligned}
$$
第一行按 (2)、(3) 至多
$$
C(k/m)\sum_{i,l} B_{il}^2(1+D_i+D_l)\le C k(\mu+\overline D).
$$
第二行置 $s_i^2=\sum_{l\ne i}B_{il}^2\|A_l'\|_2^2$。若为零该项消失，否则在 $|v|=1/s_i$ 上因奇偶正交，除 $g_i$ 以外各二阶范数平方和至多 $m+C+1$。所以二次系数总和绝对值至多
$$
C\max_i\|g_i\|_2\sum_i s_i^2
\le C k^{3/2}(\mu+\overline D)
$$
因为 $\max D_i\le m\overline D$，且 $\sum_i s_i^2\le Ck(\mu+\overline D)$。积分 $u$ 即知
$$
\left|L(0)-\prod_i(z_0+\xi_i)\right|
\le C k^{3/2}(\mu+\overline D).\tag{5}
$$

## 5　独立常数的乘积

写 $D_*=\overline D+H^2$。对于 $J(v)=\prod_i(z_0+v\xi_i)$，有
$$
\sum_i |z_0+v\xi_i|^2\le m-k+2|v|\sqrt k H+|v|^2 k\overline D.
$$
若 $0<D_*\le1/16$，在 $|v|=1/(2\sqrt{D_*})$ 上右侧至多 $m-3k/4+\sqrt k\le m+C$，故
$$
|J(1)-z_0^m-z_0^{m-1}\sum_i\xi_i|\le C D_*.\tag{6}
$$
$D_*=0$ 时显然。若 $D_*>1/16$，$J(1)$ 由 (3) 有界，$|z_0|^{m-1}\sqrt k H\le C$，后者用 $k\le m,\ m\ge2$ 及 $(1-k/m)^{(m-1)/2}\le e^{-k/4}$。增大常数仍得 (6)。

合并 (4)、(5)、(6)，$E_{P}\prod_iF_i(T_i)$ 减去常数和一次项后，在所取复圆上绝对值至多 $C k^{3/2}(\mu+\overline D+H^2)$。当 $k\ge2$ 时，减去的两项均含 $z_0^{m-1}$，不影响目标系数。取对应多重系数再除以 $\sqrt{N_{\boldsymbol k}}$，与 [107 第 2 节](107-spectrum-audit.md) 相同，代价至多 $e^{C\sqrt d\log(2+d)}$。每个 $h_{2j}$ 都有 $q^j$，故被估计的系数归一化后正好为 (1) 左侧。
