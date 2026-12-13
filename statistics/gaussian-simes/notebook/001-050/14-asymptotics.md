# 14　一个无需逐个排名优化的界，以及哪一档排名决定了误差

2026-12-13。本文只研究 [12](12-ramps.md) 的上界，所有渐近式都针对这个界。实际高斯 Simes 拒绝概率的最优常数仍未知。推导待独立核查。

## 1　有限维的简式

沿用 $X=|N(0,1)|$，$G(x)=2\overline\Phi(x)$，$\mathcal R(x)=\phi(x)/\overline\Phi(x)$，$z_u=G^{-1}(u)$，$t=\alpha/m$，且 $0<\alpha\le 1/e$。对 $z\ge\mathcal R(0)$ 定义
$$
a(z)=\mathcal R^{-1}(z),\quad C(z)=G(a(z))/G(z),\qquad D(z)=\log C(z).
$$
则
$$
F_\Sigma(\alpha)\le m Q_*\le\alpha C(z_t)<e\alpha. \tag{1}
$$
这里 $C$ 严格递增，计算右侧只需要解一个标量方程。

证明。12 第 4 节的可行点给出 $q_k/t\le C(z_{kt})<e$。剩下只要证单调性。写 $a=a(z)$，有
$$
\mathcal R'(a)=\mathcal R(a)(\mathcal R(a)-a)
=1-\operatorname{Var}(X\mid X\ge a)\in(0,1).
$$
后式由一次分部积分算出条件二阶矩 $1+a\mathcal R(a)$。因此当 $u>0$ 时
$$
G(a+u)/G(a)=\exp\left[-\int_0^u\mathcal R(a+v)\,dv\right]
>\exp(-zu-u^2/2).
$$
从 0 到无穷积分，左侧为条件平均超额 $z-a$，右侧为 $\overline\Phi(z)/\phi(z)=1/\mathcal R(z)$。故
$$
D'(z)=\mathcal R(z)-z/\mathcal R'(a)=\mathcal R(z)-1/(z-a)>0 .
$$
这就得到 (1)。事实上只要 $\alpha\le G(\mathcal R(0))$，上述选点仍可用，概率界再与 1 取小即可。

## 2　大维数时的展开

固定 $0<\alpha\le1/e$，令 $m\to\infty$，$x=z_t$，$L=\log x$。记 $k_*$ 为使 $q_k$ 取最大值的任一排名。以下论证得到
$$
\begin{aligned}
k_* &= 4L+\log(4L)+O(1),\\
\boxed{\displaystyle \log(Q_*/t)
=1-\frac1{2x^2}+\frac{5/2-\log(4L)+o(1)}{x^4}.}
\end{aligned} \tag{2}
$$
因此 $Q_*/t\to e$，其与 $e$ 的差等价于 $e/(4\log(m/\alpha))$。这说明有限维的严格改进不能直接变成统一小于 $e$ 的常数。最大值来自缓慢增长的排名，$k_*\sim 2\log\log m$。

### 2.1　正态尾与反函数

逐次分部积分有
$$
1/\mathcal R(v)=v^{-1}-v^{-3}+3v^{-5}-15v^{-7}+O(v^{-9}),
$$
余项可由下一项绝对值控制，因为 $\int_v^\infty u^{-2j}\phi(u)\,du\le v^{-2j-1}\phi(v)$。取倒数、再反解得
$$
\begin{aligned}
\mathcal R(v)&=v+v^{-1}-2v^{-3}+10v^{-5}+O(v^{-7}),\\
a(z)&=z-z^{-1}+z^{-3}-4z^{-5}+O(z^{-7}).
\end{aligned}
$$
第二行可直接代入第一行检验，$\mathcal R'(v)\to1$ 保证反解误差。于是
$$
D(z)=\tfrac12(z^2-a(z)^2)+\log(\mathcal R(z)/z)
=1-\frac1{2z^2}+\frac5{2z^4}+O(z^{-6}).
$$
对 $1\le k\le\lceil6L\rceil+1$ 一致地，若 $z=z_{kt}$，则
$$
\log k=\int_z^x\mathcal R(v)\,dv
=(x^2-z^2)/2+O(\log k/x^2).
$$
事实上 $\mathcal R(v)\ge v$ 先给出 $x^2-z^2\le2\log k$，再用 $\mathcal R(v)-v=O(1/v)$。因此
$$
D(z_{kt})=1-\frac1{2x^2}+\frac{5/2-\log k}{x^4}
+O\left(\frac{1+(\log k)^2}{x^6}\right). \tag{3}
$$

### 2.2　截去最右尾带来的修正

在 $k\to\infty,\ k\le\lceil6L\rceil+1$ 下，证明
$$
q_k/t=C(z)\big[1-e^{-k}(1+o(1))\big],\qquad z=z_{kt}. \tag{4}
$$
此表述意指任意这样的序列上余项均趋零。记 $l_0=z-a(z)$，$l_*$ 是 12 式 (1) 中最优的长度参数。定义
$$
U(l)=\frac{E(X-z+l)_+}{lG(z)},\qquad
H(l)=\frac{E(X-z-(k-1)l)_+}{lG(z)}.
$$
对 $l>0$，$U(l)-H(l)=Q(z-l,z+(k-1)l)/t$。$U$ 在 $l_0$ 处取最小值 $C(z)$，因为 $U'(l)$ 的符号是 $z-\mathcal R(z-l)$ 的符号。于是
$$
H(l_0)\le C(z)-q_k/t\le H(l_*). \tag{5}
$$

对充分大的 $k$，由 13 第 2 节有内部解。写 $a_*=z-l_*, b_*=z+(k-1)l_*$。条件均值等式给出
$$
\mathcal R(a_*)-z=(\mathcal R(b_*)-z)\,G(b_*)/G(a_*)>0,
$$
因此 $l_*<l_0$。也有 $l_*>1/(2z)$。事实上在 $l=1/(2z)$ 记端点为 $a,b$，则 $\mathcal R(a)-z\sim1/(2z)$，而
$$
0<(\mathcal R(b)-z)G(b)/G(a)\le O(k/z)\exp(-(k-1)/2)=o(1/z).
$$
这里使用 $\mathcal R(v)\ge v$。所以 $[a,b]$ 上的条件均值大于 $z$，12 第 5 节的导数为负，严格凸性给出所需下界。

把这两个长度界代回条件均值等式，并用 $\mathcal R'(v)\to 1$，得到
$$
0\le z(l_0-l_*)=O(ke^{-(k-1)/2}).
$$
故 $l=l_0$ 或 $l=l_*$ 时均有 $zl\to1$ 和 $k|zl-1|\to0$。对于 $b=z+(k-1)l$，
$$
\frac{H(l)}{C(z)}
=\frac{G(b)}{G(a(z))}\frac{\mathcal R(b)-b}{l}
=\exp[-k+o(1)](1+o(1)).
$$
确实，$b-a(z)=(k-1)l+l_0$，$\int_{a(z)}^b\mathcal R(v)dv=z((k-1)l+l_0)+O(k^2/z^2)=k+o(1)$，且 $\mathcal R(b)-b\sim1/b\sim1/z$。结合 (5) 即得 (4)。另外，对任意固定 $k$，仅用可行点 $l_0$ 就得到 $\limsup q_k/t\le e(1-e^{-k})<e$。这一上界也适用于最优长度为 0 的前两档。

### 2.3　定位最大项

取试验排名 $j=\lceil5L\rceil$。由 (3)、(4)，$\log(q_j/t)=D(z_{jt})+o(x^{-4})$。所以 $k_*\to\infty$，任意有界排名都达不到这个值。又由严格单调性，若 $k\ge\lceil6L\rceil$ 则
$$
\log(q_k/t)\le D(z_{\lceil6L\rceil t})\le D(z_{jt})-x^{-4}(\log(6/5)+o(1)),
$$
故 $k_*<\lceil6L\rceil$。若沿子列 $k_*\le3L$，则 (4) 使对数值至少损失 $(1+o(1))x^{-3}$，而 (3) 中 $D(z_{k_*t})-D(z_{jt})=O((1+\log L)x^{-4})$，矛盾。

在 $3L-1\le k\le\lceil6L\rceil$ 上结合 (3) 与 (4)，对相邻两档相减得
$$
\log(q_{k+1}/q_k)
=-\frac{1+o(1)}{kx^4}+(1-e^{-1}+o(1))e^{-k}. \tag{6}
$$
由于 $k=O(L)$，(3) 的余项本身是 $o(1/(kx^4))$，式 (4) 的对数化余项为 $o(e^{-k})$。两种误差按各自尺度控制即可。对 $k_*$ 的后一差用非正、前一差用非负，明确得到
$$
\log(1-e^{-1})+o(1)\le k_*-4L-\log k_*
\le1+\log(1-e^{-1})+o(1).
$$
故 $k_*=4L+\log(4L)+O(1)$，$e^{-k_*}=O(1/(Lx^4))$。代回 (3)、(4) 得 (2)。最后 $x^2\sim2\log(m/\alpha)$ 直接来自 2.1 的正态尾展开。

以上是当 $m\to\infty$ 时的定位。对 $m=100,1000$ 等具体数值应使用 12 的区间计算，不能用渐近定位作为整数排名的证书。

## 3　用有限个区间排除极多排名

[certify_limit.py](../checks/certify_limit.py) 用 $\alpha=1/20$，给定表中的整数 $x_0$，定义
$$
m=\left\lceil\frac{1}{20G(x_0)}\right\rceil,\quad
G(x_0)/(1+20G(x_0))\le t\le G(x_0).
$$
不生成这个整数，也不生成任何高维样本。以这个区间计算 $z_{kt}$。当自变量超过 1000 时，以 2.1 的分部积分公式取 14 项及下一项的余项界，避免直接计算极小尾概率时区间过宽。对 $k<K$，前两档直接取 $k$，其他档将满足 2.2 节条件均值等式的长度在正区间内夹住，用
$$
q_k/t=\big[G(a_*)+(k-1)G(b_*)\big]/(kt)
$$
获得区间。对所有 $k\ge K$ 同时用 $C(z_{Kt})$ 控制。每次比较都要求严格区间分离，使用 288 位二进制精度。

| $x_0$ | $K$ | 唯一最大排名 | $Q_*/t$ 近似 |
|---:|---:|---:|---:|
| 16 | 44 | 13 | 2.7129701255 |
| 128 | 68 | 23 | 2.7181988676 |
| 2048 | 100 | 34 | 2.7182815044 |
| 65536 | 140 | 48 | 2.7182818281 |

[完整区间](../results/limit-checks.txt) 还给出 $k_*-4L-\log(4L)$ 与 $x^4(\log(Q_*/t)-1+1/(2x^2))+\log(4L)$。后者由 (2) 预期趋于 $5/2$，收敛很慢。这些是针对有限维公式的交叉检查，不能单靠有限例子推出极限。
