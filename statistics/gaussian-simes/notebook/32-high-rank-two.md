# 32　秩至多二时，所有检验数共用一个靠近 1 的水平区间

2026-12-13。证明草稿，待独立审查。沿用 [31](31-acceptance.md) 的正权重、$A,Q,B_i$ 和全部条件积分记号。

**命题。** 存在绝对常数 $\alpha_*<1$，使得对每个 $\alpha_*<\alpha<1$，任意有限项数、正权重和秩至多二的相关矩阵都有 $B_i\ge1$，从而拒绝概率至多为 $\alpha$。若合并相同直线后有一对不正交的不同直线，则严格小于 $\alpha$。没有假设最小权重、夹角或非零相关的下界。这里未给出 $\alpha_*$ 的数值。

思路是先固定一个检验 $i$，在平面内剩一个标准正态变量。另一个变量的两种符号可能各自亏损。亏损迫使触发集合内的方向都偏向同一侧。如果两个符号的触发集合有公共成员，反向有一项一阶补偿，二阶余量用来支付两个集合的权重差。偏转特别大的成员需要在 $x$ 上积分才可支付。第 31 篇末的例子说明直接逐点比较有困难。

以下 $a=z_\alpha\downarrow0$。$c,K$ 表示可逐行改变的绝对正常数，$O,\lesssim,\asymp$ 都使用绝对常数。小量对 $0<x\le a$、权重、项数、方向和下文出现的 $0<q<1$ 一致。$x=0$ 的值不影响积分。只需处理合并后至少两条不同直线。

## 1　几个一维估计

写 $R=g/G$。在 $t\ge0$ 上
$$
R(t)\asymp1+t,\qquad c\le R'(t)\le 1 .
$$
确实 $R'=R(R-t)$，$R(t)>t$ 由正态尾积分可得。上界用条件于标准正态超过 $t$ 后的方差 $1+tR-R^2>0$。对 $t\ge1$，
$$
g(t)-tG(t)=\int_t^\infty(s-t)g(s)\,ds\ge c g(t)/t^2
$$
由积分到 $t+1/t$ 即得，再用 $G(t)\le g(t)/t$ 可得导数下界。其余用紧性。

写 $b=b_q=z_{\alpha q}$，$\delta=b-a$，定义
$$
L(q)=\frac{g(b)-q g(a)}{1-q},\qquad J(q)=\frac{\delta g(b)}{1-q}.
$$
因 $1-q=\alpha^{-1}\int_a^b g(s)ds\asymp\min(\delta,1)$，有
$$
L(q)\asymp q(1+b),\qquad J(q)\asymp q(1+b)^2,\qquad
0<L'(q)=\frac{\int_a^b(b-s)g(s)ds}{(1-q)^2}\lesssim1+b. \tag{1}
$$
第一项还用了 $g(b)-q g(a)=\alpha q[R(b)-R(a)]$。若 $p\ge q/2$，则 $b_p\le b_q+K$，由 $R\ge R(0)$ 即得。

**两种偏移的一致展开。** 令 $u=\sqrt{1+r^2}$，$r>0$，$r(1+b)\le K x$，其中 $K$ 固定。则对 $\epsilon=\pm1$，
$$
\frac{qG(au+\epsilon r x)-G(bu+\epsilon r x)}{1-q}
\ \ge\ \epsilon L(q)r x+cJ(q)r^2 . \tag{2}
$$
证明。令 $h=a(u-1)+\epsilon r x$，则 $|h|=O(r x)$，$b|h|=O(x^2)$。把 $G(bu+\epsilon r x)$ 写成 $G(b+h)$ 减去从 $b+h$ 到 $b+h+\delta(u-1)$ 的密度积分。后者为 $(1+O(x^2))g(b)\delta(u-1)$，因为 $b\delta(u-1)=O(x^2)$。对
$$
U(h)=qG(a+h)-G(b+h)
$$
有 $U(0)=0$，$U'(0)=(1-q)L(q)$，并在从 0 到 $h$ 的区间上有 $|U''(s)|\le K'\delta g(b)$。当 $\delta\le1$ 时，对 $t g(t)$ 用有界导数和 $1-q=O(\delta)$；当 $\delta>1$ 时直接用 $g(b+s)\asymp g(b)$、$q\lesssim g(b)$。所以除以 $1-q$ 后余项是 $O(J(q)r^2 x^2)$。利用 $u-1\sim r^2/2$，且 $L(q)a(u-1)\ge0$，得到 (2)。关键是余项在 $q\uparrow1$ 时仍然有效。

## 2　预留可积分的正项

令 $N=a^{-1/8}$，$H=\alpha+N x^2$。在每一侧记
$$
E_\sigma=\sum_{j\ne i} w_j(C_j-H)_+,\quad
D'_\sigma=D_\sigma-\tfrac12 E_\sigma,\quad
W_\sigma=\sum_{j\in S}w_j(C_j-C)+\sum_{j\notin S,\ j\ne i}w_j(C_j-F)_+ .
$$
由 31 式 (3)，
$$
D'_\sigma\ge \Delta'+\tfrac12 W_\sigma,\qquad
\Delta'=\Delta-\tfrac12 q(C-H)_+-\tfrac12(1-q)(F-H)_+. \tag{3}
$$
特别是 $W_\sigma\ge\sum_{j\ne i}w_j(C_j-C)_+$。

我们先证当 $C>H$ 时 $\Delta'\ge\Delta/2\ge0$。令 $v$ 为达到 $T=\max_{j\in S} T_j$ 的成员的带符号参数 $\sigma r_j$，$u_v=\sqrt{1+v^2}$。此时 $h=a-T=v x-a(u_v-1)>N x^2$，由 $g\le1$ 得最后一步。故 $v>N x$，并有
$$
\frac{u_v-1}{h}\ge\frac{v}{(1+u_v)x}\longrightarrow\infty
$$
一致成立（按 $v\le1$ 和 $v>1$ 分开）。因为 $y\ge T+\delta u_v$，
$$
\frac{F}{q C}
\le\exp\{\delta h-R(0)\delta(u_v-1)\}. \tag{4}
$$
这是对 $R$ 积分，在长度 $\delta$ 的平移段利用 $R'\le1$，余下长度 $\delta(u_v-1)$ 用 $R\ge R(0)$。所以
$$
\Delta\gtrsim q\,\frac{\min(\delta(u_v-1),1)}{1-q}
\gtrsim q\min(u_v-1,1)\gg q h .
$$
此处 $\gg$ 表示左边与右边之比一致趋于无穷大，因 $h\le a$。而 $F\le q C$，$(F-H)_+\le q(C-H)_+$。式 (3) 所作扣除至多 $q h$，结论成立。若 $C\le H$ 则 $\Delta'=\Delta$。因此 $\Delta'<0$ 必有 $\Delta'=\Delta<0$。

## 3　亏损一侧的结构

若 $\Delta'<0$，则 $T<a$，否则 $y\ge T+\delta$ 和 $R$ 不减将给出 $F\le q C$。因此
$$
F>q C>\alpha q,\quad y<b,\quad b u_j-\sigma r_j x<b\quad(j\in S).
$$
于是所有 $\sigma r_j>0$。仍取第 2 节的 $v$。由 (4) 和 $F>q C$ 得
$$
R(0)(u_v-1)<a-T\le v x,\qquad b(u_v-1)<v x.
$$
第一式给出 $v=O(x)$，两式给出 $v(1+b)=O(x)$。取 $r=\min_{j\in S}\sigma r_j>0$，$u=\sqrt{1+r^2}$，同样 $r(1+b)=O(x)$。

由 $T\le y-\delta u$，得
$$
\Delta\ge \frac{qG(y-\delta u)-G(y)}{1-q}.
$$
右侧分子为负，且在 $bu-r x\le s\le y$ 内 $qG(s-\delta u)-G(s)$ 为负并递增。事实上 $G(s)/G(s-\delta u)$ 递减，而 $g(s)>qg(s-\delta u)$ 由 $R$ 递增得到。区间左端减 $\delta u$ 仍为 $au-r x>0$。将 $y$ 换为该左端，应用 (2)，得到
$$
\Delta'\ge -L(q)r x+cJ(q)r^2\ge -K q x^2 .
\tag{5}
$$
另有 $T\ge au-r x$，所以 $C\le\alpha+r x$，并由 $F=q C-(1-q)\Delta$ 得
$$
F=\alpha q+O(q x^2).
\tag{6}
$$

## 4　两侧合并，暂时容许少量损失

定义
$$
\mathcal M=\sum_{j\ne i} w_j
{\bf1}\{|r_j|>N^2 x,\quad a u_j-|r_j|x\le a+N x^2\}.
$$
要证明对充分小的 $a$ 一致有
$$
D'_++D'_-+N x^2\mathcal M\ge0 . \tag{7}
$$
反设存在 $a\downarrow0$ 的违反序列。每次选 $\Delta'<0$ 的一侧为正侧，若两侧均为负，选触发集合质量较大的一侧。交换符号时把全部 $r_j$ 取反。正侧记 $S,q,b,C,F,T,r,u$，负侧记 $S',p,b_p,C',F',T'$，后一侧的 $\Delta'$ 记为 $\Delta'_-$。由 (3)、(5) 和选侧规则，
$$
W_++W_-=O(q x^2),\qquad \mathcal M=O(q/N),\qquad \Delta'_-\le O(qx^2). \tag{8}
$$
把 $|r_j|\le N^2 x$ 的成员称为小参数成员，两个符号的 $C_j$ 对他们都满足 $C_j^\pm=\alpha+O(N^2x^2)=1-o(1)$，因为 $a N^2\to0$。$S$ 中其余成员都计入 $\mathcal M$，因 $T<a$。因此 $S$ 中有 $(1-o(1))q$ 的质量为小参数成员，由 $W_-\ge\sum w_j(C_j^--C')_+$ 知 $C'\ge\alpha-O(N^2x^2)$，从而 $T'=o(1)$。

### 4.1　必有公共成员，且 $p\ge q/2$

若 $F'\le4/5$，则 $S\setminus S'$ 中每个小参数成员给 $W_-$ 的贡献至少为自身质量的 $1/10$。由 (8)，公共成员质量至少为 $q-\mathcal M-O(qx^2)=(1-o(1))q$。

若 $F'>4/5$，则 $y_-=G^{-1}(F')\ge\sqrt{b_p^2-x^2}$，这是把 $b_p\sqrt{1+s^2}+sx$ 对实数 $s$ 取最小。所以 $p\ge 4/5-o(1)$。还必有 $T'\le a+O(x^2)$。只需验证 $T'>a$ 的情形，此时 $\Delta'_-$ 未扣除任何量。由 $y_-\ge T'+b_p-a$ 和 $R'\ge c$，
$$
\Delta'_-\ge p C'\frac{1-\exp[-c(b_p-a)(T'-a)]}{1-p}
\gtrsim T'-a .
$$
这里用了 $T'=o(1)$、$b_p$ 有界和 (1) 之前的 $1-p$ 估计。于是 (8) 给出所需。故 $S'$ 中所有非小参数成员也都计入 $\mathcal M$。若 $q\le 7/10$，由 (6) 有 $F\le 7/10+o(1)$，而 $S'\setminus S$ 中小参数成员质量至少为 $1/10-o(1)$，这与 $W_+=o(1)$ 矛盾。因此 $q>7/10$，两集合必有公共成员。这种情形也有 $p\ge q/2$。

### 4.2　反向一阶项抵消

任取公共成员，其 $r_j\ge r>0$，故 $T'\ge au+r x>a$。使负侧 $T'$ 达到最大的成员其参数绝对值必至少为 $r$，因为 $|s|<r$ 时 $a\sqrt{1+s^2}+sx<au+r x$。故 $y_-\ge T'+(b_p-a)u$，从而
$$
\Delta'_-=\Delta_-\ge
\frac{pG(T')-G(T'+(b_p-a)u)}{1-p} . \tag{9}
$$
确切地说，(9) 右边可用 $au+r x$ 代替 $T'$ 作下界。先由 $C'=1-o(1)$ 和 $R'\ge c$ 得
$$
K q x^2\ge \Delta'_-\ge
c p\,\frac{\min\{(b_p-a)(T'-a),1\}}{1-p}.
$$
由 $p\ge q/2$ 知 $(1+b_p)(T'-a)=O(x^2)$。在 $au+r x\le t\le T'$，令 $d=b_p-a$。则
$$
\log\frac{g(t+d u)}{p g(t)}
=\log\frac{R(b_p)}{R(a)}
-d(t-a)-d(u-1)(t+d)-\tfrac12 d^2(u-1)^2 .
$$
首项至少 $c\min(d,1)$，由 $R'\ge c$ 和 $a$ 小得到。其余三项总绝对值为 $O(x^2\min(d,1))$，因 $r(1+b_p)=O(x)$ 且 $(1+b_p)(T'-a)=O(x^2)$。故该对数为正，(9) 的右端关于 $T'$ 递增。现在用 (2) 得
$$
\Delta'_-\ge L(p)r x+cJ(p)r^2 . \tag{10}
$$

### 4.3　触发质量不同时的支付

由 (3)、(5)、(10)，若 $p\ge q$ 即得 (7)。下设 $p<q$，令 $U$ 是 $S\setminus S'$ 中小参数成员的质量。则 $q-p\le U+\mathcal M$。由 (1) 及 $p\ge q/2$，
$$
[L(q)-L(p)]r x\le K(q-p)(1+b)r x\le K(U+\mathcal M)x^2 . \tag{11}
$$
$\mathcal M$ 项由 (7) 左边最后一项吸收。若 $F'\le4/5$，则 $W_-\ge U/10$，也足够。

余下 $F'>4/5$，此时 $q,p$ 有绝对正下界，$b$ 有界，故 (11) 左侧至多为 $K(q-p)r x$，(5) 中的二次正项至少为 $c r^2$。若 $1-p\le10 r x$，则所需至多 $10 K r^2 x^2$，由二次正项支付。

若 $1-p>10 r x$，对 $S\setminus S'$ 中每个小参数成员写 $s=r_j$，则 $r\le s\le N^2 x$。因 $a(u_j-1)\le a s^2/2=o(sx)$，由中值定理一致有
$$
C_j^+=\alpha+(g(0)+o(1))s x,\qquad
C_j^-=\alpha-(g(0)+o(1))s x .
$$
又 $C\le\alpha+r x$，由 (9) 或 $T'>a$ 有 $F'\le p\alpha$。若 $s x\ge (1-p)/2$，则 $C_j^+-C\ge (1-p)/5$。否则 $C_j^--F'\ge(1-p)/5$。故 $W_++W_-\ge U(1-p)/5$。当 $1-p$ 仅比 $r x$ 大常数倍时需要同时使用二次项。具体地，由 $q-p\le1-p$ 和 $q-p\le U+\mathcal M$，
$$
(q-p)r x\le \mathcal M r x+
\min(U,1-p)r x\le\mathcal M r x+\sqrt{U(1-p)}\,r x .
$$
乘任意固定 $K$ 后，第一项由 $N x^2\mathcal M$ 吸收，第二项用 $2\sqrt{U(1-p)}\,r\le U(1-p)+r^2$，由 $\tfrac12(W_++W_-)+c r^2$ 吸收。这与违反 (7) 矛盾，证明逐点估计。

## 5　积分支付与严格性

最后证明
$$
\int_0^a g(x)\tfrac12(E_++E_-)\,dx
\ge \int_0^a g(x)N x^2\mathcal M\,dx, \tag{12}
$$
只要有一项 $r_j\ne0$ 就严格。按单个成员比较，约掉其权重。令 $s=|r_j|>0$，$v=\sqrt{1+s^2}$，只保留有利一侧 $G(av-sx)$，且在 $[0,a]$ 有 $g(x)\asymp1$。

* 对 $0<s\le1$，取 $l=\min(a,s/(16N))$。当 $3l/4\le x\le l$ 时，$sx-a(v-1)\ge sl/4$。若 $l=a$ 用 $v-1\le(\sqrt2-1)s$；若 $l=s/(16N)$ 用 $aN\to0$。于是 $G(av-sx)-H\ge c s l$，因 $g(t)\ge 1/2$ 在 $[0,a]$ 上成立，而 $N x^2\le sl/16$。左侧贡献至少 $c s l^2$。右侧贡献至多 $K N\min(a,s/N^2)^3$。当 $s\le16Na$，二者之比（右除左）为 $O(N^{-3})$。当 $16Na<s<N^2a$，该比至多 $K s^2/(N^5 a^2)=O(1/N)$。当 $s\ge N^2 a$，该比至多 $K Na/s=O(1/N)$。
* 对 $s>1$，取 $a-a/(4s)\le x\le a$。则 $av-sx\le a(\sqrt2-1+1/4)$，故 $G(av-sx)-H\ge c a$，用到了 $Na\to0$。左侧至少为 $c a^2/s$。计入右侧要求 $s(a-x)\le a+N x^2$，故区间长度至多 $2a/s$，右侧至多 $K N a^3/s$。
* $s=0$ 时双方都为零。

所以 (12) 成立。合并 (7)、(12) 和 31 式 (2)，每个 $B_i\ge1$，只要 $i$ 有一个不正交且不同直线的伙伴就严格。再由 31 式 (1) 得命题。若所有不同直线均正交，秩至多二时只可能有一条直线或两条互相独立的直线，直接得等号。

**范围。** 对每个 $a$，(7) 中的逐点负项只为积分服务。证明允许 $a\downarrow0$ 时检验数增大、权重趋于零或方向趋于平行，但需要秩至多二。没有据此获得固定低水平或任意秩的控制。
