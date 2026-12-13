# 292　允许大组和水平趋近 1 的尾界

2026-12-13。解析证明草稿。本路线接 [71](../051-100/71-energy-shares.md) 至 [74](../051-100/74-energy-combine.md)，在原始等权系统中允许越来越多项接近重合。以下各步统一使用原始网格，删项或合并后不改变网格。最终陈述见 [296](296-growing-rows.md)。

## 1　统一记号

置 $G(x)=2\bar\Phi(x),\ g=2\phi,\ z_v=G^{-1}(v)$。原始 $m$ 项，$t=\alpha/m,\ b=z_t$。所有幂次比较均随 $t\downarrow0$ 一致，$t^{o(1)}$ 可吸收固定常数及 $b$ 的固定幂。由 Mills 界，$b^2=2\log(1/t)+O(\log\log(1/t))$，$x\le g(x)/G(x)\le x+1/x$。固定
$$
 e=10^{-6},\quad u=24e,\quad D=t^{-9e},\quad
 \mu=t^{4e},\quad K=t^{-u},\quad \lambda=Kt,\quad
 1-\alpha=:\delta\ge t^e .
$$
$Z_i$ 为任意联合中心高斯变量，边际方差为 1，相关系数 $\rho_{ij}$，$a_{ij}=|\rho_{ij}|$，$p_i=G(|Z_i|)$。记 $\sigma_{ij}=\sqrt{1-a_{ij}^2}$。称 $a_{ij}>\mu$ 的对为强边。以下允许
$$
 \#\{j\ne i:a_{ij}>\mu\}\le D,\qquad
 M:=\max_i\sum_{j\ne i} a_{ij}\le t^{-0.95}. \tag{1}
$$
后者只在后文使用。各位置质量 $t_i$ 为 $t$ 的正整数倍，至多 $2Dt$，质量和至多 $\alpha$。未合并的等权系统为 $t_i=t$。可以采用任意子系统，仍以原来的 $t,\alpha$ 检查条件。绝对相关只减小的协方差路径也继承 (1)。

对非空集 $S$ 写 $t(S)=\sum_{i\in S}t_i$。若对每个 $i\in S$ 有 $p_i\le t(S)$ 则称它成功。所有成功集的并仍成功，称为最大成功集，无则为空。常用的截断规则将门槛 $v$ 换成 $\min(v,\lambda)$，等价于将所有 $p_i>\lambda$ 改成 1。即使 $\lambda/t$ 不是整数，两者也等价。截断后每个坐标的绝对值只用至多 $K+1$ 个门槛，均在 $[z_\lambda,b]$。

## 2　强制一批位置入选

给定子系统和非负偏移 $h\le 10D^2 t$，偏移与子系统总质量之和不超过 $\alpha$。定义
$$
 Q_h(c)=h+\max\{t(S):p_i\le c(h+t(S))\ \text{对所有 }i\in S\},
 \qquad 1\le c\le1+\delta/4 ,
$$
包含空集。记 $Q_h=Q_h(1)$。例如 $h$ 可以是子系统以外若干被强制设为零的 p 值的总质量。则
$$
 \Pr(Q_h(c)>\lambda)\le t^{20} .\tag{2}
$$

**证明。** 取 $x=\lambda(1+\delta/8)^j,\ j=0,1,\ldots$，只用 $x\le\alpha$ 的网格。若 $Q_h(c)\in[x,x(1+\delta/8)]$，令 $v=c(1+\delta/8)x,\ k=x/t,\ w_i=t_i/t$，则
$$
 \sum_i w_i\mathbf1_{\{p_i\le v\}}\ge k-h/t,\qquad
 \sum_i w_i v\le(1-\delta)(1+\delta/4)(1+\delta/8)k
 \le(1-\delta/2)k .
$$
这里 $v\le1-\delta/2$，$h/t\le10D^2=o(t^e K)$，故出现至少 $\delta k/3$ 的中心化偏差。

按强边贪心着色，颜色数 $q\le1+D$。记 $Y_i=\mathbf1_{\{p_i\le v\}}-v$，$W=2D$。对固定正整数 $p$ 及一个颜色类 $C$，设 $s_C=\sum_{i\in C}w_i$。有
$$
 \left\|\sum_{i\in C}w_iY_i\right\|_{2p}
 \le t^{-o(1)}\big[W+\sqrt{W s_C v}+s_C v\mu\big]. \tag{3}
$$
这是 71 第 2.2 节的加权版本。具体地，把 $2p$ 次方展开。某项有 $l$ 个不同下标，其中只出现一次的有 $s\ge(2l-2p)_+$ 个。沿该子阵从独立到实际协方差作直线插值。在独立点，一次非对角协方差求导在两个相应坐标上各求一次密度导数，可用高斯 Fourier 变换验证。若某个只出现一次的下标未被触及，积分中有一个均值为零的独立因子。又每个坐标的总导数阶数必须为偶数，否则翻号后积分为零。因此独立点前 $s$ 个次数 $0,\ldots,s-1$ 都为零。

由于 $2p$ 固定，同色子阵沿整段与单位阵的算子范数差至多 $2p\mu$。第 $s$ 阶密度导数绝对值至多
$$
 C_p\mu^s(1+\|y\|)^{2s}e^{C_p\mu\|y\|^2}\prod_{i=1}^l\phi(y_i).
$$
对任意正整数 $a$，$|Y_i|^a\le\mathbf1_{\{|Z_i|\ge z_v\}}+v$。因 $v\ge t,\ z_v\le b,\ \mu b^2=o(1)$，用方差 $1+O_p(\mu)$ 的正态尾积分，逐坐标代价至多 $v$ 乘固定对数幂。Taylor 余项给出的期望绝对值上界为 $t^{-o(1)}\mu^s v^l$，$s=0$ 时直接用密度界。该重复模式的权重之和不超过 $W^{2p-l}s_C^l$，每个不同坐标只保留一次权重求和。置 $y=s_Cv/W$，则 $y^l\mu^s\le1+y^p+(y\mu)^{2p}$，当 $p<l\le2p$ 时用后两项的几何插值。这证明 (3)。

三角不等式及 $\sum s_C\le1/t,\ v\le2kt$ 给出
$$
 k^{-1}\left\|\sum_i w_i Y_i\right\|_{2p}
 \le t^{-o(1)}\left(\frac{qW}{k}+\sqrt{\frac{qW}{k}}+\mu\right)
 \le t^{3e-o(1)} .
$$
所以除以 $\delta$ 后仍有 $t^{2e-o(1)}$。取固定 $p=\lceil 10/e\rceil$，用 Markov 不等式，再对 $O(\delta^{-1}\log(1/t))$ 个网格点求和得 (2)。这里的高阶矩只用于存在性证明，不需要生成这么大的子阵。

## 3　给定一个投影的整个短区间

若以一个标准正态投影 $x$ 为自变量，其余投影为 $Y_j(x)=c_j x+V_j$，$|c_j|\le1$，残差整体独立于 $x$。用 $Q_h^x$ 表示在同一残差下按这些投影计算的最大质量。则
$$
 \Pr_V\big\{\exists x\in[z_\lambda,b+1/b]: Q_h^x>\lambda\big\}\le t^{16}. \tag{4}
$$
若在某处有见证质量 $w>\lambda$，把 $x$ 改成距离不超过 $t^2$ 的任意 $x'$，原来过线的投影绝对值仍至少为 $z_w-t^2$。因为 $0<z_w\le b$ 且风险率在 $[0,b]$ 至多 $C(1+b)$，有 $G((z_w-t^2)_+)\le(1+\delta/4)w$。原成功集合在放宽后的门槛仍可行。在 $x'$ 的标准正态测度中，这个区间质量至少 $c t^3$，由 $\phi(b+1/b+t^2)\ge c t$ 得到。对残差取期望，用 (2) 的 $c=1+\delta/4$ 并除以 $c' t^3$ 得 (4)。不需要给定整个其余向量后的条件密度。

第 2 节包括 $h=0$。因此用截断规则计算任一个取值在 $[0,1]$ 的最大成功集函数，期望误差至多 $t^{20}$。
