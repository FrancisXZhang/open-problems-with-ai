# 1224　两对检验的和方向可以完全重合

2026-12-15。解析归约，待独立复核。这里把四项等权的一个三参数问题分解成多组一维积分，保留奇异端点。记 $A_R(\alpha)$ 为双侧高斯 Simes 接受概率，目标是 $A_R(\alpha)\ge1-\alpha$。

## 1　模型

取 $-1<r,s<1$ 和 $-1\le c\le1$。令
$$
 a_r=\sqrt{(1-r)/2},\qquad b_r=\sqrt{(1+r)/2}.
$$
设 $S,S'$ 为相关 $c$ 的标准正态组成的高斯对。取独立标准正态 $T,T'$，二者也与该对独立。令
$$
 X_\pm=a_r S\pm b_r T,\qquad Y_\pm=a_s S'\pm b_s T'.
$$
每项均为标准正态。按 $X_+,X_-,Y_+,Y_-$ 排列的相关阵为
$$
 R(r,s,c)=
 \begin{pmatrix}
 1&-r&d&d\\ -r&1&d&d\\ d&d&1&-s\\ d&d&-s&1
 \end{pmatrix},
 \qquad d=\tfrac12 c\sqrt{(1-r)(1-s)} .                                \tag{1}
$$
固定两对内部相关时，四条交叉相关相等的所有可行矩阵均由 (1) 给出。在单位和、差坐标下，$R-I$ 分解为标量 $r,s$ 及
$$
 \begin{pmatrix}-r&2d\\ 2d&-s\end{pmatrix}.
$$
这也证明了可行性与 $|c|\le1$ 等价。$|c|=1$ 时秩为 3。例如 $r=s=1/3,c=-1$ 给出全部非对角元 $-1/3$，四个原变量的和恒为零。

## 2　把接受事件写成六个函数的乘积和

令 $z_i=\Phi^{-1}(1-i\alpha/8)$，$i=1,2,3,4$。若 $p\in(j\alpha/4,(j+1)\alpha/4]$ 则标签为 $j$，超过 $\alpha$ 则标签为 4。接受当且仅当四个标签升序逐一至少为 $1,2,3,4$。边界概率均为零。

给定 $S$，写 $x=a_r|S|$。两项绝对值从大到小为 $x+b_r|T|,\ \bigl|x-b_r|T|\bigr|$。设 $D_{ij}$ 表示对内较小标签至少为 $i$ 且较大标签至少为 $j$ 的条件概率，$1\le i<j\le4$。那么
$$
 D_{ij}=
 \left[
   \operatorname{erf}\left(\frac{\min(z_i-x,x+z_j)}{\sqrt2 b_r}\right)
   -\operatorname{erf}\left(\frac{\max(0,x-z_j)}{\sqrt2 b_r}\right)
 \right]_+ .                                                          \tag{2}
$$
因为 $b_r|T|$ 被限制在上述上、下限之间。令 $(a,b,d_1,d_2,e,g)=(D_{12},D_{13},D_{14},D_{23},D_{24},D_{34})$。定义
$$
 W_r=(d_2-e/2,\ b-d_1/2,\ a-d_1/2),\qquad
 C_r=(d_1-e,\ e-g,\ g).                                                \tag{3}
$$
这里的下标 $r$ 保留了对 $S$ 的依赖。两个向量都是偶函数，分量均在 $[0,1]$。它们也是对固定标签函数的条件期望。记 $W_s,C_s$ 为对 $S'$ 的相应函数。则
$$
 A_R(\alpha)=\mathbb E[W_r(S)^\top C_s(S')+C_r(S)^\top W_s(S')].         \tag{4}
$$

为验证 (4)，把 [1201 的六类](../1196-1205/1201-pairs-modes.md) 中未出现标签 4 的三类 $12,22$ 合一、$13$ 单列、$23,33$ 合一，得到概率向量
$$
 N=(a-b,\ b-d_2-d_1+e,\ d_2-e).
$$
含 4 的类别 $14,24,(34,44)$ 的概率向量恰是 $C_r$。其余对内标签不会接受。没有任何 4 必然拒绝。含 4 的左侧类别与右侧三类 $N$、三类 $C$ 的接受矩阵分别为
$$
 B=\begin{pmatrix}0&0&1\\0&1&1\\1&1&1\end{pmatrix},\qquad
 E=\begin{pmatrix}0&1&1\\1&1&1\\1&1&1\end{pmatrix}.
$$
两边都含 4 的贡献各分一半，恰好 $W_r=BN+EC_r/2$。给定两个和方向以后，两个差方向独立，因此得到 (4)。这个证明允许 $S'=\pm S$。

## 3　所有 $c$ 同时使用的下界

用 $h_j$ 表示概率型 Hermite 多项式除以 $\sqrt{j!}$。对六个标量函数 $Y_r$ 分别计算
$$
 m_h(Y_r)=\mathbb E[h_{2h}(S)Y_r(S)],\qquad
 V(Y_r)=\mathbb E Y_r(S)^2-\sum_{h=0}^H m_h(Y_r)^2 .
$$
记向量系数为 $w_h(r),u_h(r)$，顺序对应 $W_r,C_r$。令
$$
 B_h=w_h(r)^\top u_h(s)+u_h(r)^\top w_h(s),\quad
 P_j=\sum_{h=0}^j B_h,\quad
 L=\sqrt{V(W_r)}^\top\sqrt{V(C_s)}+\sqrt{V(C_r)}^\top\sqrt{V(W_s)}
$$
其中 $V$ 和根号逐分量计算。写 $t=c^2$。由 $\mathbb E[h_i(S)h_j(S')]=1_{i=j}c^i$ 和偶性，
$$
 A_R(\alpha)=\sum_{h\ge0}t^h B_h.
$$
该矩公式可由高斯指数生成函数直接得到，包含 $c=\pm1$。Parseval 和 Cauchy–Schwarz 给出绝对收敛以及 $\sum_{h>H}|B_h|\le L$。因此 $H\ge1$ 时
$$
 \begin{aligned}
 A_R(\alpha)&\ge (1-t)\sum_{j=0}^{H}t^j P_j+t^{H+1}(P_H-L)\\
             &\ge (1-t)B_0+t M,\qquad
 M=\min(P_1,\ldots,P_H,P_H-L).                                          \tag{5}
 \end{aligned}
$$
第一行是截断多项式减去 $t^{H+1}L$。第二行除 $P_0$ 以外各系数的和为 $t$。单个 $B_h$ 可以为负。

固定 $q\in(0,1)$，假设 $|r|,|s|\le q$。由第 1 节的分解，
$$
 \|R-I\|_{\rm op}\le q\ \Longleftrightarrow\
 t\le T_q(r,s):=\min_{\sigma=\pm1}
 \frac{(q+\sigma r)(q+\sigma s)}{(1-r)(1-s)} .                           \tag{6}
$$
当 $q=17/20$，小于等于该界的区域已有 [1222](../1217-1223/1222-dense-levels.md)。对余下区域，只需检查 (5) 右端在 $t=1$ 和 $t=T_q$ 的下界。按两个参数的矩形分段时，可把 $T_q$ 换成矩形上的下界。
