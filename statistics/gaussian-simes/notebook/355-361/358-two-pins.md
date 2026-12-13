# 358　固定两个极端位置时，如何估计其余坐标过线的概率

2026-12-13。解析草稿，待独立复核。接 [356](356-smooth-event.md) 第 3 节。以下均设
$$
 1/a\le h\le T^{1/2000},\qquad
 \mu=\Pr(E)\le T^{-1/4},\qquad A_m(D)\le2
$$
并允许将固定的 $D$ 再增大。$T=\log m,\ L=\log(mh),\ t=e^{-L}$，$J=\lceil T^{1/1000}\rceil$，$X_{ij}=T|\rho_{ij}|$ 对 $i\ne j$，$X_{ii}=0$。

## 1　需要转移的两个事件

取任意两个不同位置 $i,j$，写 $P=\{i,j\}$，$R_P$ 为其相关子阵。以同一组条件残差 $V$ 定义
$$
 Z_P(y)=y,\qquad Z_l(y)=V_l+R_{lP} R_P^{-1}y\quad(l\notin P),
 \qquad V\sim N(0,R_{P^c}-R_{P^c P}R_P^{-1}R_{P P^c}).
$$
只对二阶子阵求逆，残差可奇异。取四种符号 $\epsilon\in\{\pm1\}^2$，相应矩形为
$$
 \mathcal B_\epsilon=
 \left\{y:\ |\epsilon_d y_d-\sqrt{2T}|
         \le 100\log T/\sqrt T,\ d=1,2\right\}.
$$
各符号的事件取并。令 $b_{ij}$ 为存在某个这样的 $y$ 使 $Z(y)$ 满足 $E$ 的残差概率。对整数 $K_a\le K\le J$，令 $b_{ij}(K)$ 为某个这样的 $y$ 和某个 $K\le k\le J$ 满足
$$
 \#\{l\notin P:G(|Z_l(y)|)\le kt\}\ge k-2
$$
的残差概率。因矩形紧且条件闭，这些事件可测。取仅依赖 $a$ 的 $K_a$ 足够大。本篇证明
$$
 \begin{aligned}
 \frac1{m^2}\sum_{i\ne j} X_{ij}e^{C_0 X_{ij}} b_{ij}
   &\le C_a T^{-1/100},\\
 \frac1{m^2}\sum_{i\ne j} X_{ij}e^{C_0 X_{ij}} b_{ij}(K)
   &\le C_a (T^{-1/100}+K^{-500}).
 \end{aligned}\tag{1}
$$
$C_0$ 是任意预先固定的正常数，$D$ 可依赖它。关键在于先允许在同符号的小矩形内移动两个位置，再转回原始分布。

## 2　选取比最极端值更常见的条件

令 $p_*=T^{10}/m$。固定一组符号，另取 $w$ 满足 $\epsilon_d w_d>0,\ p_*\le G(|w_d|)\le2p_*$。由正态 Mills 界，这整个区域包含在 $\mathcal B_\epsilon$。具体地 $z(s)^2=2s+O(\log s)$，这里由 $e^{-x^2/2}/(3x)\le G(x)\le e^{-x^2/2}$ 对 $x\ge1$ 可直接核对常数 100。该区域记为 $D_{ij}$，它在 $(Z_i,Z_j)$ 下的概率至少为
$$
 c p_*^2 e^{-C X_{ij}}. \tag{2}
$$
因为 $r_{ij}\le1/100$，两个坐标均为 $O(\sqrt T)$，二元密度相对独立的对数比绝对值不超过 $C X_{ij}$。

对 $l\notin P$ 写 $U_l=X_{il}+X_{jl}$，则
$$
 \sup_{y\in\mathcal B_\epsilon}|Z_l(y)-Z_l(w)|
 \le d_l=C U_l(\log T)/T^{3/2}.
$$
对 $U_l\le T^{1/10}$ 的位置，这个移动带来的影响一致很小。

* 对真实计数，若在任一 $y$ 满足 $G(|Z_l(y)|)\le kt$，则在 $w$ 满足 $G(|Z_l(w)|)\le (1+o(1))kt$。只需在门槛 $z(L-\log k)$ 附近用风险率上界 $C\sqrt T$。
* 对凸函数 $C_s$，在 $U=\sqrt T\le s\le L$ 有 $|\partial_x\log C_s(x)|\le C(1+\sqrt T)/\sigma^2$，对任意实数 $x$ 成立。确实在 $x\ge0$ 时，两个非负函数项中靠近的那项较大，其导数绝对值也较大。若其参数为负，用正态风险率，非负时用切线公式。用偶性处理另一半轴。因此 $C_s(Z_l(y))\le(1+o(1))C_s(Z_l(w))$。

对固定的两个位置，$m^{-1} C_s(y_d)$ 一致超多项式小。当 $s\le T-\sqrt T$ 时，$e^s/m\le e^{-\sqrt T}$ 且切线因子至多是 $T$ 的固定次幂。当 $s>T-\sqrt T$ 时，由 $b=1-T^{-1/4}$ 得 $z(s)-b|y_d|\ge c T^{1/4}$，故两项的正态左尾足够小。

## 3　大位移的总概率

对 $U_l>T^{1/10}$ 的位置，有
$$
 \begin{aligned}
 \Pr_V(\exists y\in\mathcal B_\epsilon:G(|Z_l(y)|)\le Jt)
   &\le C Jt e^{C U_l},\\
 \mathbb E_V\sup_{y\in\mathcal B_\epsilon} C_s(Z_l(y))
   &\le C T^C e^{C U_l}\qquad(\sqrt T\le s\le L).
 \end{aligned}\tag{3}
$$
确实，$|Z_l(y)|\le |V_l|+e_l$，$e_l=C U_l/\sqrt T$，$V_l$ 方差至多 1。第一式将正态门槛降低 $e_l$ 再用风险率上界，允许降到零。第二式的 $C_s$ 非负，在绝对值上不减。对 $x=z(s)$，若 $b e_l>x/2$，则 $s\le C e_l^2\le C U_l$，直接用切线延长的至多线性增长。若 $b e_l\le x/2$，把两个门槛都降至 $x-b e_l$。为明确绝对值的处理，对任意 $v$ 有
$$
 C_s(|v|+e_l)\le
 \frac{G(x-b e_l)}{G(x)} C_{-\log G(x-b e_l)}(v).
$$
分子中靠近的一项不变，另一项只会增大。前因子至多 $e^{C U_l}$，后因子对 $V_l$ 的期望至多对标准正态的期望，后者由 356 式 (1) 的单项估计至多 2。该估计在 $x/2$ 仍有效。

令例外残差事件为这些位置中有一个在任意 $y$ 过 $Jt$，或它们在某个网格点对 $m^{-1}\sum C_s$ 的贡献在任意 $y$ 达到 $T^{-1}$。由 (3) 和网格点数 $O(T^3)$，其概率在 $i\ne j$ 上的和除以 $m^2$ 超多项式小。因为
$$
 m^{-3}\sum_{i,j,l\ \mathrm{互异}}
 \mathbf1_{\{U_l>T^{1/10}\}}e^{C U_l}
 \le 4 e^{-(D-2C)T^{1/10}/2},
$$
用 $U_l\le2\max(X_{il},X_{jl})$ 即得。这里只收费一次，不对可能的 $y$ 求并集上界。

## 4　回到原始概率

在非例外残差上，第 1 节的第一个事件发生就意味着对每个上文的 $w$ 都有 $M_*(Z(w))\ge h_c$，因为 $h_0-h_c\ge c_a h$。第二个事件发生就意味着存在 $K\le k\le J$ 使 $Z(w)$ 的第 $k-2$ 个 p 值不超过 $(k-2)/(mh_e)$。这里用了
$$
 (1+o(1)) kt\le (k-2)/(m h_e)
$$
对 $K\ge K_a$ 成立，因为 $h_e/h\le1-(1-a)/16$，可取 $K_a\ge128/(1-a)$。因此两个事件分别蕴含原始向量落入固定事件
$$
 F_1=\{M_*\ge h_c\},\quad
 F_2=\{\exists l\in[K-2,2J]:p_{(l)}\le l/(m h_e)\}
$$
在 $Z_P\in D_{ij}$ 时发生。由 (2) 和残差独立性，对固定符号的残差概率，扣除例外后至多 $C p_*^{-2}e^{C X_{ij}}\Pr(F_b,Z_P\in D_{ij})$，$b=1,2$。

为核对求和时的权重，先对 **不加权** 的残差概率取平均。定义
$$
 W=\frac1{m^2p_*^2}\sum_{i\ne j} e^{C X_{ij}}\,
            \mathbf1_{\{p_i,p_j\le 2p_*\}} .
$$
有 $\mathbb E W^2\le C'$。将两对展开，出现 $d=2,3,4$ 个互异下标时，联合尾概率至多 $C p_*^d e^{C Z_*}$，由 355 第 2 节。连同两个权重一起取标签平均后至多 $C p_*^d$。再计入标签数量和归一化是 $O((m p_*)^{d-4})=O(1)$。因此每个不加权平均至多 $C\Pr(F_b)^{1/2}$ 加超多项式小量。四组符号相加仍成立。

最后用 $0\le b_{ij},b_{ij}(K)\le1$ 及 $\mathbb E_{ij} X_{ij}^2 e^{2C_0 X_{ij}}\le C$ 再做一次 Cauchy。由 356 式 (4)、(6)，两个原始事件的概率分别至多 $T^{-1/25}$ 和 $T^{-1/25}+C_a K^{-2000}$。这证明 (1)，没有以无条件的过线概率直接替代固定两个极端值后的概率。
