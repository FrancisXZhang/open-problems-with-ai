# 559　只用原坐标的联合尾比较不足以支付误留损失

2026-12-14。关于证明方法边界的解析结果，待独立复核。构造的整组变量**不服从联合高斯分布**。原猜想尚未解决。

## 1　命题

任给 $n\ge3$ 个正质量 $t_i$，$\alpha=\sum_i t_i<1$。存在关于坐标置换和逐项调号不变的连续分布，满足下列性质。

1. 每个真子向量都由相互独立的标准高斯组成。整个向量有密度，与独立标准高斯密度的比在 $[2/3,4/3]$ 内。
2. 记 $p_i=2\bar\Phi(|X_i|)$，$E_L(q)=\{p_i\le q,\ i\in L\}$。对任意原坐标中心盒 $C=\bigcap_i\{p_i>c_i\}$、非空 $L$ 和 $0<r<q<1$，
$$
 \frac{\Pr(C\cap E_L(r))}{r}\le
 \frac{\Pr(C\cap E_L(q))}{q}. \tag{1}
$$
   还允许 $c_i=0$，即不限制该项。单项时给定 $p_i=x$ 后，其他项落在任意这种盒子中的条件概率随 $x$ 不减。
3. 累计权重 Simes 误报率 $F$ 严格超过 $\alpha$。

因而 [554](../553-558/554-pruning.md) 树内所用的**全部**比较以及任意真子系统内的独立等式加起来仍然不够。一般证明如果用 [553](../553-558/553-joint-tail.md)，还可使用非坐标的凸集或其他高斯约束。[560](560-slab-rigidity.md) 说明旋转后的薄层能识别此例。

## 2　构造和盒子比较

取 $0<b<1$，$c=1-b$，$0<\varepsilon\le1/3$，令
$$
 f(u)=\mathbf1_{\{u>b\}}-c,\qquad
 H(x)=\int_x^1 f(u)\,du=\min\{cx,b(1-x)\}.
$$
在单位立方体上用密度 $1+\varepsilon\prod_i f(p_i)$。任一坐标积掉后得到常数 1。独立抽取公平符号 $\eta_i$，令 $X_i=\eta_i\Phi^{-1}(1-p_i/2)$。于是第 1 条成立。整组协方差为单位阵，却没有联合独立性。

单项时给定 $p_i=x$，其他坐标落入盒子的概率为
$$
 \prod_{j\ne i}(1-c_j)+\varepsilon f(x)\prod_{j\ne i}H(c_j),
$$
确实不减。再乘 $\mathbf1_{\{x>c_i\}}$ 仍然不减，对 $0<x<q$ 取平均得到 (1)。

设 $k=|L|\ge2$，$P(q)=\Pr(C\cap E_L(q))$，$V(q)$ 是相应的均匀体积，即
$$
 V(q)=\prod_{i\in L}(q-c_i)_+\prod_{i\notin L}(1-c_i).
$$
有 $P\le(1+\varepsilon)V$，且 $P-(1-\varepsilon)V$ 不减，因为被积密度之差非负，积分集合嵌套。这两个函数都绝对连续。由 $qV'\ge kV$ 几乎处处得到
$$
 qP'-P\ge \big[k(1-\varepsilon)-(1+\varepsilon)\big]V\ge0.
$$
这证明了全部实门槛的比较。任取更小的正 $\varepsilon$ 可使密度比一致逼近 1。

## 3　带符号乘积的接受积分

用 $A_S$ 表示只看 $S$ 中的项、质量保持原值时没有成功子集的事件。约定空集被接受。定义
$$
 J(S)=\int \mathbf1_{A_S}\prod_{i\in S} f(p_i)\,dp_i,\qquad J(\varnothing)=1.
$$
若 $S$ 非空，接受时必有某个 $p_i>t(S)=\sum_{j\in S}t_j$。指定非空 $B\subseteq S$ 的所有这些项都超过 $t(S)$ 后，任何含它们的集合都不能成功，故余下的条件恰为 $A_{S\setminus B}$。容斥得
$$
 J(S)=\sum_{\varnothing\ne B\subseteq S}(-1)^{|B|-1}
         H(t(S))^{|B|}J(S\setminus B). \tag{2}
$$
这条递推对任意可积实函数 $f$ 都成立。取 $f=1$ 时，独立接受概率为 $1-t(S)$。例如由归纳把右边的 $J(S\setminus B)$ 换成 $1-t(S)+t(B)$，合并常数项与逐坐标项，令 $h=1-t(S)$，得到 $h[1-(1-h)^{|S|}]+t(S)h(1-h)^{|S|-1}=h$。故原构造有
$$
 F=\alpha-\varepsilon J(I),\qquad I=\{1,\ldots,n\}.
$$

回到第 2 节的 $f$。单项 $J(\{i\})=H(t_i)$。若 $|S|=s\ge2$ 且每个真子集总质量至多 $b$，则
$$
 J(S)=(-1)^s H(t(S))^{s-1}(t(S)-b)_+. \tag{3}
$$
对 $s$ 归纳。由前一步，(2) 里剩余至少两项的贡献均为零。只剩单项和空集，合并为 $(-1)^sH(t(S))^{s-1}[ct(S)-H(t(S))]$，恰得 (3)。

## 4　奇偶两种选择

将质量从小到大编号，$t_1\le\cdots\le t_n$。

**奇数项。** 取 $b=\alpha-t_1$，令 $h=H(\alpha)=b(1-\alpha)$。由 (3)，
$$
 F-\alpha=\varepsilon t_1h^{n-1}>0 .
$$
例如等权三项在 $\alpha=1/20$，取 $\varepsilon=1/3$，超额恰为 $361/64800000$。

**偶数项。** 此时 $n\ge4$。取 $d=t_1+t_2$，$b=\alpha-d$，$h=H(\alpha)$。每个至多 $n-2$ 项的子集质量至多 $b$。在 (2) 中，除单项和空集以外，还需保留有 $n-1$ 项的剩余集。对它们用 (3)，得到
$$
 F-\alpha=\varepsilon h\left[
    \sum_i (d-t_i)_+ H(\alpha-t_i)^{n-2}
                 -d h^{n-2}\right].
$$
只取 $i=1,2$ 已严格为正，因为两个系数之和为 $d$，且 $H(\alpha-t_i)=b(1-\alpha+t_i)>h$。这就覆盖任意权重和任意水平。
