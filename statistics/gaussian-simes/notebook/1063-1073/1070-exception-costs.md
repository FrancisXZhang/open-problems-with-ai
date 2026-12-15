# 1070　低相关部分的截断、尾部和跨行合计

2026-12-15。计算机辅助证明草稿，待独立复核。完成 [1069 式 (1)](1069-row-exceptions.md)。使用该篇全部记号。取 $T=7.1,\ z_0=2.25$，记
$$
        t=s^2-1,\qquad p_*=a_0^2/2-\kappa>0 .
$$
下面仅在 $O_i$ 非空时将额外份额 $C$ 的积分截断到 $x\le sT$。若 $O_i$ 为空，直接对全部 $x<X$ 用 [1063](1063-first-level.md)。

## 1　截断内的反向项和被移出的项

在截断内取实际双侧选择含 $i$ 的任一点 $x<X$，记其正态门槛为 $z$。按 1063 式 (3)，将 $P_i\cup M_i$ 中正向达标的成员一起提高到 $X$，每个投影至少增加 $d(X-x)$。其余入选成员分成两类。第一类是 $P_i\cup M_i$ 中反向达标的成员，须有 $-V_j/(1+r_j)\ge z$。第二类是 $O_i$ 中任一方向的入选成员，须有
$$
                     D_j'=\min(sT,\, |V_j|+d\,sT)\ge z ,
$$
因为 $z\le x\le sT$。按 1063 式 (4) 对每道门槛取首次出现的位置，只需把其中的求和换成上述两类并将速度换为 $d$。因此两类成员可以分别估计。第一类用 1063 式 (6)，第二类每个标签最多计入
$$
             \frac{\alpha w_j}{d}
                \mathbb E\left[\frac{\mathbf1_{\{D_j'\ge a\}}}{G(D_j')}\right].
                  \tag{1}
$$
这里的分类不需要双侧最大集随 $x$ 单调。

**第一类。** 对 $P_i$ 保留标准差因子，按 1063 式 (6) 取 $r_j\ge c$，总扣除量至多
$$
  \frac{\phi(a_0)\sigma}{2d_0a_0c}e^{-ca_0^2/(1-c)}
       s\,e^{-(1/2+c/(1-c))a_0^2t} W_i
     \le 0.00005\,s^{-4}e^{-\kappa t}W_i . \tag{2}
$$
这里用 $(1/2+c/(1-c))a_0^2-\kappa>5/2$ 和 $\log s\le t/2$。对 $M_i$ 则只用 $r_j\ge d$，丢弃 1063 式 (6) 中末尾指数因子，得到至多
$$
             \frac{\phi(a_0)}{2d_0^2 a_0}
                       s^3 e^{-a_0^2t/2}e_i
               \le 10\,s^3 e^{-a_0^2t/2}e_i . \tag{3}
$$

**第二类。** 对 $a\le y\le sT$，因 $\operatorname{Var}V_j\le1,\ a>d\,sT$，
$$
    \Pr(D_j'\ge y)\le G(y-d\,sT),\qquad
    \frac{G(y-d\,sT)}{G(y)}
       \le \exp(d\,sT\,\lambda(y))\le\exp(d_0T\lambda(y/s)).
$$
用 1063 第 2 节的测度 $\nu$ 按层对 (1) 积分。原子给出 $y=a$ 处的尾比，连续部分给出尾比乘 $\lambda(y)dy$。换元 $y=su$ 并用 $\lambda(su)\le s\lambda(u)$，再用 $\alpha\le g(a)/a$，得到第二类总扣除量不超过
$$
 \begin{aligned}
 &s^3 e^{-a_0^2t/2}\,w(O_i)\,
       \frac{2\phi(a_0)}{a_0d_0}\left(
         e^{d_0T\lambda(a_0)}+
            \int_{a_0}^T\lambda(u)e^{d_0T\lambda(u)}\,du\right)\\
 &\hspace{30mm} \le 180\,s^3e^{-a_0^2t/2}\,w(O_i) . \tag{4}
 \end{aligned}
$$
若有任意 $j\in O_i$，对 $k\in P_i\cap P_j$ 有
$$
    r_{ik}\le d_0 r_{jk}+\sqrt{1-r_{jk}^2}\le d_0 c+\sigma.
$$
第一步是沿第 $j$ 个单位方向分解内积后用 Cauchy 不等式。第二步用右侧函数在 $r_{jk}\ge c$ 时递减。公共部分质量至少为 $1-2e$。因此
$$
          W_i\ge(1-2e)\sqrt{1-(d_0c+\sigma)^2}/\sigma>0.9 . \tag{5}
$$
特别地，不论 $O_i$ 是否为空，都有 $w(O_i)\le e W_i/0.9$。

## 2　截断外的尾部

本节只在 $O_i\ne\varnothing$ 时使用。因 $G(z_0)<G(a_0)/2$，$G(sz_0)<\alpha/2$，后一步用 $G(sz_0)/G(sa_0)$ 随 $s$ 递减。在 $x\ge sT$ 时，若 $P_i$ 中正向投影达到 $sz_0$ 的成员权重至少为一半，则它们含 $i$ 且一起成功。因此在 $X>x$ 时，至少 $1-e-1/2$ 的权重没有达到该门槛。取未达到权重的期望，可得
$$
 \Pr(X>x)\le\frac{1}{0.49}
       \bar\Phi\!\left(\frac{cx-sz_0}{\sigma}\right),
$$
因为 $cx>sz_0$，每个 $P_i$ 中的投影均值至少为 $cx$，条件标准差至多为 $\sigma$。

设 $A_0=(cT-z_0)/\sigma>0$。将 $x=sT+y$ 代入，使用
$$
 \bar\Phi(sA_0+vy)\le
    \frac{\phi(sA_0)}{sA_0}\exp(-sA_0vy),\qquad
 \lambda(x)\le sT+1/(sT)+y .
$$
截断外的份额被积函数至多为 $\lambda(x)$，因为 $G(x)\le\alpha q(x)$。故其期望最多为
$$
 \begin{aligned}
   \int_{sT}^\infty \lambda(x)\Pr(X>x)\,dx
    &\le \frac{\phi(A_0)}{0.49 A_0^2v}
           \left(T+\frac1T+\frac1{A_0v}\right)s^{-1}e^{-A_0^2t/2}\\
    &\le 0.00032\,s^{-4}e^{-\kappa t} .
 \end{aligned} \tag{6}
$$
最后一步用 $A_0^2/2-\kappa>3/2$。可再乘 $W_i/0.9$，见 (5)。无截断的行没有此项。

## 3　按行再按全表求和

对 $s\ge1$，
$$
               s^7 e^{-p_*t}\le6.4,\qquad
               s^5 e^{-p_*t}\le2.2 . \tag{7}
$$
将 $x=s^2$ 代入，$x^{n/2}e^{-p_*(x-1)}$ 在 $x=n/(2p_*)>1$ 处达到最大。

先暂时放下 (3)。将 (2)、(4)、(6) 从 1069 式 (2) 或 (3) 中扣除。若 $b\le sB$，用 (7) 的第一项，余下至少
$$
 s^{-4}e^{-\kappa t}W_i
  \left(0.00230-0.00005-(0.00032+180e\cdot6.4)/0.9\right).
$$
若 $b\ge sB$，用 (7) 的第二项，余下至少
$$
 s^{-2}e^{-\kappa t}W_i
  \left(0.00125-0.00005-(0.00032+180e\cdot2.2)/0.9\right).
$$
两个括号均超过 $0.00039$。再扣 (3)，得到
$$
                   1-H_i\ge
     s^{-4}e^{-\kappa t}(0.00039 W_i-64e_i). \tag{8}
$$

最后使用各行的关系。令 $\sigma_{ij}=\sqrt{1-r_{ij}^2}$。它等于两个单位方向的秩一正交投影矩阵之差的 Frobenius 范数除以 $\sqrt2$，故满足三角不等式。若 $r_{ij}<c$，则 $\sigma_{ij}>\sigma$，对公共部分 $P_i\cap P_j$ 的每个 $k$ 都有 $\sigma_{ik}+\sigma_{jk}>\sigma$。按 $w_k$ 求和得到
$$
            1-2e\le W_i+W_j .
$$
对所有 $r_{ij}<c$ 的有序对按 $w_iw_j$ 求和，即有
$$
         \sum_i w_i e_i\le\frac{2e}{1-2e}\sum_i w_i W_i
                     <3e\sum_i w_i W_i
$$
其中最后一个严格比较仅在右侧为正时用，否则两侧均为零。将 (8) 乘以 $\alpha w_i$ 后求和，得到
$$
 \boxed{\qquad
   \alpha-F\ \ge\
      0.00019\,\alpha s^{-4}e^{-\kappa t}\sum_iw_i W_i .
 \qquad} \tag{9}
$$
若存在相关绝对值小于 $c$ 的边，则由上述公共部分比较，$\sum_iw_i W_i>0$。若不存在这样的边，则只有所有方向重合时右边才为零。等号分类随之成立。

## 4　有限核验

[程序](../checks/check_sparse_exceptions.py)使用 144 位二进制精度的 Arb。[日志](../results/sparse-exceptions-checks.txt)保留两套积分网格。1069 的小中位数积分沿用 [1067](1067-first-level-table.md) 的程序，更换 $\mu$ 与 $K_0$。大中位数积分加入 $(1-e)$ 因子，分段数与小中位数积分的 $u$ 分段数相同。两套 $(u,q)$ 分段数为 $(240,160)$ 和 $(379,257)$。式 (4) 中积分用 360 和 521 等分，因 $\lambda$ 递增，用右端点上和。其余常数直接比较。
