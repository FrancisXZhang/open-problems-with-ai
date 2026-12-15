# 1093　用未标准化的组均值比较原检验

2026-12-15。解析证明草稿，待独立复核。以下比较完全不限制组间相关。与 [1091](../1088-1092/1091-two-dependent.md) 相比，组内各项须更接近同一直线。比较保留组均值方差的下降量，允许组内存在任意多个极小权重的成员。

## 1　记号

取任意有限个联合标准高斯边际 $Z_i$，正权重 $w_i$ 合计 1。将它们分为 $k$ 组，第 $D$ 组的总权重 $g_D$ 至少为 $m_0>0$。可先将各变量分别乘以确定的符号，不改变双侧检验。定义
$$
   M_D=\sum_{i\in D}\frac{w_i}{g_D}Z_i,\quad
   d_D=1-\operatorname{Var}(M_D),\quad
   Y_i=Z_i-M_D,\quad t_i^2=\operatorname{Var}(Y_i)\quad(i\in D).
$$
有
$$
         V:=\sum_i w_i t_i^2=\sum_D g_D d_D .
$$
这是组内平方差分解。设 $\operatorname{Var}(M_D)\ge c>0$，$t_i\le v$。若同组相关绝对值至少为 $c>1/2$，则如 [1082](../1082-1087/1082-reference-shift.md) 调号使同组相关均至少为 $c$，于是方差下界成立，且可取 $v=\sqrt{2(1-c)}$，因为
$t_i^2\le\sum_{j\in D}(w_j/g_D)\operatorname{Var}(Z_i-Z_j)$。

令 $G=2\bar\Phi,\ g=2\phi,\ \lambda=g/G$，对 $0<q\le1$ 写 $z(q)=G^{-1}(\alpha q)$，$a=z(1),\ b=z(m_0)$。原拒绝概率 $F$ 对应存在非空集合 $S$，其成员均有 $|Z_i|\ge z(w(S))$。记 $F_M$ 为组均值按组权重作相同门槛比较的概率，即存在非空组集 $\mathcal D$，每个 $D\in\mathcal D$ 均有 $|M_D|\ge z(\sum_{D\in\mathcal D}g_D)$。这里**不把 $M_D$ 再除以其标准差**。

取 $e>0$ 满足
$$
          e\le a,\qquad 2e\lambda(a)\le m_0,\qquad
          C=4/m_0+1/(e m_0\lambda(a)).
$$
定义
$$
          T=\sum_i w_i |Y_i|\mathbf1_{\{|Y_i|\ge e\}}.
$$

## 2　确定性归约

若有成功集 $S$，置 $q=w(S),\ z=z(q)$。把满足 $|M_D|\ge z-e$ 的组全部选出，组成 $\mathcal D$。记 $H=\sum_{D\in\mathcal D}g_D$，$p_D=w(S\cap D)/g_D$。对入选组定义 $T_D=\sum_{i\in D}(w_i/g_D)|Y_i|\mathbf1_{\{|Y_i|\ge e\}}$。断言
$$
              |M_D|\ge z-2e(1-p_D)-4T_D\quad(D\in\mathcal D). \tag{1}
$$
若 $p_D\le1/2$，直接用选组条件。否则令 $\epsilon$ 为均值的符号，零点任选。对 $i\in D\cap S$，同号时 $\epsilon Y_i\ge z-|M_D|$。反号时 $|Y_i|\ge z\ge e$，且 $z-\epsilon Z_i\le2|Y_i|$。对 $i\in D\setminus S$，用 $\epsilon Y_i\ge-e-|Y_i|\mathbf1_{\{|Y_i|\ge e\}}$。以组内比例加权求和，左边为零，得到
$$
                 p_D(z-|M_D|)\le e(1-p_D)+2 T_D .
$$
除以 $p_D>1/2$ 得 (1)。

令 $L=\sum_{D\in\mathcal D}g_D(1-p_D)$，$P=\sum_{D\notin\mathcal D}g_Dp_D$。未选中的组中若有成员在 $S$，其 $|Y_i|>e$，故 $P\le T/e$。而 $q=H-L+P$。若 $H>0$，则
$$
               z(q)\ge z(H)+L/\lambda(a)-P/(m_0\lambda(a)). \tag{2}
$$
事实上 $-z'(u)=\alpha/g(z(u))=1/(u\lambda(z(u)))$。在 $(0,1]$ 上该量至少为 $1/\lambda(a)$，在 $[H,1]$ 上至多为 $1/(m_0\lambda(a))$。分别积分 $q\le H$ 和 $q>H$ 两种情形即得 (2)。

将 (1)、(2) 合并，利用 $2e(1-p_D)\le L/\lambda(a)$ 与 $T_D\le T/m_0$，有
$$
               \boxed{\quad |M_D|\ge z(H)-C T\quad(D\in\mathcal D).\quad} \tag{3}
$$
若均值检验未拒绝，至少存在一个入选组满足 $z(H)-CT\le |M_D|<z(H)$。

若 $H=0$ 且均值检验未拒绝，各组均有 $|M_D|< z(g_D)\le b$。每个 $i\in S$ 都有 $|Y_i|>e$ 且 $z\le b+|Y_i|$。于是
$$
            \boxed{\quad
      1\le\sum_i \alpha w_i\frac{\mathbf1_{\{|Y_i|\ge e\}}}{G(b+|Y_i|)} .
                    \quad} \tag{4}
$$
确实，在 $S$ 上各分母至多为 $\alpha q$。这一情形允许成功集只使用极小的权重，不能直接用一个固定的最小单项门槛。

## 3　对例外事件估计概率

取 $B\ge b,\ U=B/\sqrt c,\ r=e/v-U$，并假定
$$
      0<v<1/\sqrt2,\qquad r\ge1,\qquad
                     (1-2v^2)e^2\ge2v^2 .
$$
定义
$$
 \begin{aligned}
 E_0&=\frac{\exp(\lambda(B)^2/2-(1-2v^2)e^2/(2v^2))}
                  {m_0 v^2\sqrt{1-2v^2}},\\
 E_1&=\frac{k\,2^{k-1}g(0)\, C}{\sqrt c\,v}
                         \big(g(r)+U G(r)\big).
 \end{aligned}
$$
则
$$
                 \boxed{\quad F\le F_M+(E_0+E_1)V .\quad} \tag{5}
$$

**没有组被选出。** 由 $\lambda'<1$ 或直接由正态截断方差为正，
$$
 \frac{G(b)}{G(b+y)}\le e^{y\lambda(b)+y^2/2}
                     \le e^{\lambda(B)^2/2+y^2}\quad(y\ge0).
$$
用 $G(b)=\alpha m_0$。对于 $t_i>0$，
$$
 \mathbb E\left[e^{Y_i^2}\mathbf1_{\{|Y_i|\ge e\}}\right]
   =\frac{G(e\sqrt{1-2t_i^2}/t_i)}{\sqrt{1-2t_i^2}}
   \le\frac{\exp(-(1-2v^2)e^2/(2t_i^2))}{\sqrt{1-2v^2}} .
$$
函数 $x^{-2}\exp(-(1-2v^2)e^2/(2x^2))$ 在 $(0,v]$ 上不减。故 (4) 右侧的期望至多为 $E_0 V$。由 Markov 不等式完成此部分。

**至少一个组被选出。** 固定一组 $D$ 及一个含它的组集，记其总权重为 $H$。写 $\sigma_D^2=\operatorname{Var}(M_D)$，$X=M_D/\sigma_D$。把**所有** $Y_i$ 向 $X$ 投影，
$$
       Y_i=a_i X+R_i,\qquad |a_i|\le t_i,\quad
          \operatorname{Var}(R_i)\le t_i^2 .
$$
整组 $(R_i)_i$ 独立于 $X$。在 $|M_D|<z(H)$ 时 $|X|\le U$，可用
$$
       T'=\sum_i w_i(t_iU+|R_i|)
                     \mathbf1_{\{t_iU+|R_i|\ge e\}}\ge T .
$$
因此 (3) 后的区间事件概率至多为 $g(0)C\mathbb E T'/\sqrt c$，这是先固定残差，再对有界密度的 $|M_D|$ 积分所得。不能直接假设 $T$ 与 $M_D$ 独立。

对 $t_i>0$，用标准差 $t_i$ 放宽残差，记 $r_i=e/t_i-U\ge1$，第 $i$ 项的期望至多为 $w_i t_i(g(r_i)+U G(r_i))$。函数
$$
     x^{-1}[g(e/x-U)+U G(e/x-U)]
$$
在 $(0,v]$ 递增。写 $y=e/x-U\ge1$，所需的导数符号由
$(y+U)^2g(y)\ge g(y)+U G(y)$ 给出，因为 $G(y)\le g(y)/y$。故 $\mathbb E T'\le V(g(r)+UG(r))/v$。共有 $k2^{k-1}$ 个组与包含该组的组集的组合。相加得到 $E_1 V$，证明 (5)。所有 $t_i=0$ 的项直接计零。

## 4　误差随组内直径缩小

在组数固定、$m_0$ 有固定正下界、$\alpha$ 位于 $(0,1)$ 的紧区间时，若组内最小绝对相关趋于 1，则可以固定 $e>0,B<\infty$，取 $c\uparrow1,\ v=\sqrt{2(1-c)}\downarrow0$。两个误差系数都趋于零。因而
$$
                       F\le F_M+o(1)V .
$$
该估计在 $V=0$ 时仍成立，此时直接合并相同的 p 值。误差相对于 $V$ 消失这一点允许下一篇从均值的方差下降中得到严格结论。
