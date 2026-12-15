# 1113　用一个方向的额外不拒绝概率去掉对数条件

2026-12-15。解析证明草稿，待独立复核。沿用 [1109](1109-upper-core.md) 与 [1111](1111-upper-variance.md)。权重至少为 $3/4$ 且直径至多为 $a/100$ 的子集 $C$ 存在。$X$ 为它的标准化加权均值。直接假设
$$
      0.85\le\alpha<1,\qquad d_{ij}\le D,\quad 0<D\le10^{-6}.
$$
以下不使用 1109 式 (1)。记
$$
       V=\sum_{i:s_i>0}w_i\min(s_i,a^2/s_i),\qquad
       \Lambda=\left\|\sum_iw_i v_i v_i^\top\right\|_{\rm op}.
$$
将证明
$$
          \boxed{\quad \Pr(A)\ge 1-\alpha+10^{-10} a\Lambda .\quad}  \tag{1}
$$

## 1　先比较已有的不拒绝余量

用 1109 式 (4) 和该篇第 3 节，改用 1111 式 (1) 估计大门槛事件，得到
$$
      \Pr(A)\ge 1-\alpha+0.003 V - 2\cdot10^{-36}a\Lambda .
$$
这一步 $\mathbb E L\ge0.08 V,\ \mathbb ET\le e^{-1250}V$ 只要求 $s_i\le a/50$ 对 $i\in C$ 成立。若 $V\ge a\Lambda$，已经得到 (1)。下设 $V<a\Lambda$，此时 $\Lambda>0$。

取达到 $\Lambda$ 的方向 $\theta$，记
$$
     f_i=\langle v_i,\theta\rangle,\quad y=\langle W,\theta\rangle,
             \quad U_i=R_i-f_i y,\qquad P=I-\theta\theta^\top .
$$
则 $|f_i|\le s_i\le2D$，$\sum_iw_i f_i^2=\Lambda$。$x=|X|$ 与 $y$ 独立，且二者独立于全部 $U_i$。各项的绝对值可用
$$
                       r_i x+f_i y+U_i
$$
的绝对值计算。$B_P$ 仅由 $U_i$ 决定。

## 2　选出投影量级相近的一批成员

把非零 $|f_i|$ 按 $(p,2p]$ 分组，$p=D\,2^{-j},\ j=0,1,\ldots$，记每批总权重为 $W_p$。对 $p<a$ 的成员，有
$$
                a f_i^2\le \tfrac12\min(s_i,a^2/s_i).
$$
若 $s_i\le a$，使用 $a f_i^2\le a s_i^2\le0.04s_i$。否则用 $|f_i|\le2a,\ 4as_i\le1/2$。因而 $p<a$ 的贡献之和小于 $\Lambda/2$。对其余成员，
$$
       \Lambda/2<\sum_{p\ge a}4p^2 W_p
                  \le8D\max_{p\ge a}(p W_p).
$$
存在一批 $p\ge a$ 满足 $pW_p\ge\Lambda$，因为 $16D<1$。特别地，这一分支自动满足 $a\le p\le D$。

固定这批成员，其中保留 $|U_i|\le p/2$ 的项。记保留总权重为 $W_0$。因 $U_i$ 边际标准差至多为 1，$\Pr(|U_i|\le p/2)\ge p\phi(1/2)>0.3p$，包括方差为零的情形。用 $W_0\le1$ 和 1111 式 (1)，
$$
          \mathbb E[W_0\mathbf1_{B_P^c}]
              \ge 0.3p W_p-10^{-36}\Lambda\ge \Lambda/4 .           \tag{2}
$$
这里没有假设保留事件与 $B_P$ 独立。

## 3　额外的不拒绝区域

固定正交残差 $U_i$，假定 $B_P^c$。取 $x=a+t,\ 0<t\le p,\ |y|\le4$。每个保留成员的投影为
$$
          f_i(y-y_i)+r_i t,\qquad y_i=-(r_i a+U_i)/f_i .
$$
由于 $a\le p$，$|y_i|\le3/2$。应用 [1112](1112-upper-moving.md)，至少有面积 $a W_0/65536$ 的区域满足
$$
      \sum_{i\ {\rm retained}:\ |r_i x+f_i y+U_i|<a+m}w_i>m
                            \quad (0\le m\le3t).                    \tag{3}
$$

**断言。** 在这个区域中，只要 $t\ge100T$ 就一定不拒绝。这里 $T$ 是 1109 第 1 节的量，取决于完整残差 $R_i=f_i y+U_i$，与 $x$ 独立。

假设有成功集，舍掉权重 $m=1-w(S)$。由于 $x\le2D<0.225$，由 1111 第 2 节，$B_P^c$ 排除所有门槛至少为 $0.45$ 的成功集。因此 1109 第 1 节的证明仍可用，具体到式 (3) 中间一步
$$
                t\ge0.4m-8T .
$$
该篇的 $x\le9a/8$ 仅为保证 $x\le0.225$ 和随后对条带积分，在推导本式时只需 $x\le0.225$ 并已排除大门槛。故 $m\le 2.5(1+8/100)t\le3t$。成功集的门槛至少为 $a+m$，而 (3) 要求舍掉严格多于 $m$ 的权重，矛盾。

在上述矩形内的联合密度 $g(x)\phi(y)$ 处处大于 $0.7\cdot10^{-4}$。由 (2)，区域的无条件概率下界为
$$
        \frac{0.7\cdot10^{-4}}{65536}\,a\Lambda/4
                              > 2.5\cdot10^{-10} a\Lambda .
$$
还要扣除 $0<t<100T$。固定全部残差后 $x$ 的密度至多为 1，故损失至多为 $100\mathbb ET$。这一步在积分后扣除，未将 $T$ 当作与 $y$ 独立。因此
$$
       \Pr(A,\ x>a)\ge
                  2.5\cdot10^{-10} a\Lambda-100\mathbb ET .
$$

## 4　合并两个不相交的区域

在 $x<a$ 上单独用 1109 式 (3) 的证明，若 $E_{0.45}$ 不成立，拒绝的区间长度至多为 $8T$。用 1111 式 (1) 取 $P=I$，得到
$$
       \Pr(A,\ x<a)\ge1-\alpha-8\mathbb ET-10^{-36}a\Lambda .
$$
最后一项用 $1-\alpha\le a$ 且 $E_{0.45}$ 与 $x$ 独立。两侧相加，利用 $\mathbb ET\le e^{-1250}V< e^{-1250}a\Lambda$，证明 (1)。此处只用一次 $x>a$ 的余量，没有把第 1 节来自同一区域的下界重复相加。
