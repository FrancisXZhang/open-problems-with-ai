# 1010　删去半份质量造成的一阶变化

2026-12-15。解析证明草稿，待独立复核。目标是将 [1008](../1007-1009/1008-all-deletions.md) 的 5% 例子扩展到任意预定的显著性水平。这里计算多个相关对同时接近独立时的二阶系数之差。第 1011、1012 篇将确定极限的符号。

## 1　两种尺度

在 [1007](../1007-1009/1007-symmetric-deletion.md) 中令 $n=2B$ 为偶数，故原标签数为 $m=2n$，合并副本后有 $n$ 个代表、$n/2$ 对。令 $n\to\infty$，$0<\alpha\le b<1$，可沿任意子列使 $\alpha\to\lambda\in[0,b]$。写
$$
      t=\alpha/n,\qquad t'=\alpha/(n-1/2),\qquad a=z_t=\Phi^{-1}(1-t/2).
$$
原模型代表质量为 $t$。删项后，一个代表质量为 $t'/2$，其余为 $t'$。用 $C,C_{\rm del}$ 表示两系统余量关于组内共同相关 $r$ 的二阶系数，即 [1007 式 (2)](../1007-1009/1007-symmetric-deletion.md) 中的系数之和。

考察一个有向对，其两个质量分别为 $ih,jh$，其中 $h=t$ 或 $t'$，$i,j\in\{1/2,1\}$。强制第一项和强制两项时的最大总质量分别记为 $hU,hW$，另记 $V=W-U$。由 [1008 式 (2)](../1007-1009/1008-all-deletions.md)，有向系数除以 $h^2 a^2$ 后为
$$
    \mathbb E B_h(i,U,V),\qquad
    B_h(i,U,V)=\frac{i W}{2a^2}\mu(hW)\,[\mu(hU)-\mu(hW)],\qquad
    \mu(x)=\frac{2z_x\phi(z_x)}x. \tag{1}
$$
两模型使用同一个 $a=z_t$。对固定 $U,V>0$，有
$$
  B_t,\ B_{t'}\longrightarrow B_0(i,U,V)=iW\log(W/U),\qquad
                   n(B_{t'}-B_t)\longrightarrow0 . \tag{2}
$$
确实，$\mu(x)=z_x^2+1+O(z_x^{-2})$，$\dot\mu(x)=x\mu'(x)=z_x^2-1-\mu(x)\to-2$。由正态尾界，$-2<\dot\mu<-1$，故 $\mu(hU)-\mu(hW)\le2\log(W/U)$。对 (1) 按 $\log h$ 求导，第一因子的导数除以 $a^2$ 趋零，差值的导数趋零，且 $n\log(t'/t)\to1/2$。这证明 (2)。对实际出现的 $U\ge1/2$ 及 $hW\le b$，$|B_h|$ 和该导数的绝对值均至多为 $C W(1+\log(2W))$，因为 $\mu(hW)\le\mu(t/2)=O(a^2)$。需要在两种尺度间比较时，可将 $b$ 换成任何较大的固定 $b'<1$，对充分大 $n$ 仍成立。

## 2　极限求和的定义

对非负 $\xi,\eta$，设 $c=1-\xi-\eta/2>0,\ \xi+\eta<1$。对非负整数 $k,l,p,q$，定义
$$
 \begin{aligned}
 U&=i+k+p/2,\qquad V=j+l+q/2,\qquad W=U+V,\\
 P_{klpq}(i,j;\xi,\eta)
    &=c\,e^{-(\xi+\eta)W}
         \frac{\xi^{k+l}\eta^{p+q}}{k!\,l!\,p!\,q!}
                            U^{k+p} V^{l+q}\frac jV .
 \end{aligned} \tag{3}
$$
约定 $0^0=1$。$k,p$ 计只强制第一项时入选的整份和半份代表数，$l,q$ 计再强制第二项后新增的两类代表数。这里先定义级数，下一篇将验证其归一化。令
$$
 A_{ij}(\xi,\eta)=\sum_{k,l,p,q\ge0} P_{klpq}(i,j;\xi,\eta) B_0(i,U,V),
 \qquad A(i,j)=A_{ij}+A_{ji}.
$$
下文未写参数时在 $(\xi,\eta)=(\lambda,0)$ 取值，导数在边界用右导数，记 $\mathcal D=\partial_\eta-\tfrac12\partial_\xi$。这些级数和一阶导数在所需点附近绝对收敛。事实上对 $s=k+l+p+q$，上界中可用 $U,V$ 的多项式因子乘一个指数衰减。具体地，固定 $k+p=h,\ l+q=s-h$，有 $U\le i+h,\ V\le j+s-h$。对每个 $U$，$e^{-\nu U} U^h$ 在 $U\le i+h$ 上最终随 $U$ 增加，$\nu=\xi+\eta<1$。对 $V$ 也如此。有限个小 $h$ 或小 $s-h$ 用常数补足，随后用二项式公式及 $h!\ge(h/e)^h$ 得到至多固定多项式乘 $(\nu e^{1-\nu})^s$。对紧区间 $\nu\le b'<1$，一阶求导至多把 $\nu^s$ 换成 $s\nu^{s-1}$ 并多出一个 $O(1+s)$ 因子，仍有一致可和界，包含 $\nu=0$。

## 3　普通对的外部变化

先看 $i=j=1$ 的普通对。原来外部有 $N=n-2$ 个整份代表。设 $s=k+l,\ U=i+k,\ V=j+l$。由 [1008 式 (3)](../1007-1009/1008-all-deletions.md)，发生计数 $k,l$ 的概率为
$$
       p_n(k,l)=
       (1-\alpha)\frac{(N)_s}{k!l!}\,t^s U^k V^l\,\frac jV
                                      (1-tW)^{N-s-1}, \tag{4}
$$
其中 $(N)_s=N!/(N-s)!$，$s\le N$。它趋于 $P_{kl00}$。

删项后这对的外部有 $N-1$ 个整份和一个半份。若半份没有入选，计数 $k,l,0,0$ 的概率与 (4) 之比为
$$
           (1-s/N)(t'/t)^s
                   \left(\frac{1-t'W}{1-tW}\right)^{N-s-1}. \tag{5}
$$
$s=N$ 时比值取零。固定 $k,l$ 后，(5) 减 1 乘 $n$ 趋于 $-(s+\lambda W)/2$。确实，三个因子的相应一阶项分别为 $-s,\ s/2,\ -\lambda W/2$。

若半份入选，则 $(p,q)=(1,0)$ 或 $(0,1)$。这时按 (3) 相应更新 $U,V$。其概率为
$$
    (1-\alpha)\frac{(N-1)_s}{k!l!}\,(t')^{s+1}
      U^{k+p}V^{l+q}\frac jV (1-t'W)^{N-s-2}.
$$
乘 $n$ 后的极限为 $\lambda\partial_\eta P_{klpq}(\lambda,0)$，此处省略 $i,j$。而在 $p=q=0$ 时恰有
$$
 \lambda\mathcal D P_{kl00}(\lambda,0)
                      =-(s+\lambda W)P_{kl00}(\lambda,0)/2,
$$
因为 $\mathcal D c=0$。在 $\lambda=0$ 时等式由连续性成立。

## 4　误差的可和性

对任意上述配置，若 $s$ 个整份外部代表入选，则至少 $s$ 个独立均匀 p 值不超过 $h(s+3)$。其计数均值至多为 $b'(s+3)$，其中 $b<b'<1$ 固定。用指数 Markov 不等式，取 $\delta>0$ 充分小使 $b'(e^\delta-1)<\delta$，概率至多
$$
            \exp[-\delta s+b'(s+3)(e^\delta-1)]\le C e^{-c_1s}.
$$
若还需额外半份入选，再乘 $t'(s+3)$，因为它与整份代表独立。于是半份入选时即使乘 $n$ 仍有可和界。对半份未入选的部分，(5) 减 1 的绝对值至多 $C(1+s)/n$。前两因子分别用 $s/N$ 和 $e^{Cs/n}-1$，最后因子在 $s<N$ 时用 $1-(1-x)^d\le dx$ 及 $1-tW\ge1-b$。在 $s=N$ 时直接成立。不同 $k,l$ 的选择数仅为 $s+1$。结合 (2) 后的多项式界，允许把已乘 $n$ 的差逐项取极限。

## 5　合并

记原模型一对的两方向系数除以 $t^2a^2$ 后为 $B_n$，删项后一对普通对的系数除以 $(t')^2a^2$ 后为 $B'_n$，有半份成员的那一对相应为 $E'_n$。由 (2) 至 (5) 及可和性，
$$
   B_n,\ B'_n\to A(1,1),\qquad
   n(B'_n-B_n)\to\lambda\mathcal D A(1,1),\qquad
   E'_n\to A(1/2,1).
$$
第三式只需在 (4) 内将 $i,j$ 换成 $1/2,1$ 或其反序，并用 $t'$ 代替 $t$。由
$$
   \frac{C_{\rm del}-C}{t^2a^2}
       =(t'/t)^2\big[(n/2-1)B'_n+E'_n\big]-(n/2)B_n
$$
及 $n((t'/t)^2-1)\to1$，得到
$$
 \boxed{\quad
 \lim\frac{C_{\rm del}-C}{t^2 a^2}
       = A(1/2,1)-\tfrac12 A(1,1)+\tfrac{\lambda}2\mathcal D A(1,1)
       =:\mathcal G(\lambda).
 \quad} \tag{6}
$$
该式对 $\alpha\to0$ 的序列也成立。关键在于 (5) 中两种概率先相减再作估计，单独取主项不足以决定差的符号。
