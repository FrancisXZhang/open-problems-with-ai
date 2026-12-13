# 282　允许任意固定多项式数量的检验及任意复制比例

2026-12-13。解析证明草稿，待独立复核。主要变化是删去 [275](../268-276/275-overlap-unions.md) 对最大组相对平均组大小的要求。相关矩阵仍有下列两项结构限制，且水平须充分小。没有得到普遍的双侧高斯 Simes 不等式或反例，未核定新颖性。

## 1　陈述

固定 $L,H_0\ge1$，$0<\kappa\le1/2$。令 $Z\sim N_m(0,R)$，$R$ 半正定、对角为 1，$r_{ij}=|\rho_{ij}|$，$p_i=2\Phi(-|Z_i|)$。取正权重合计为 1，令 $t_i=\alpha w_i$。主张存在仅依赖这三个固定参数的正数 $\delta,\alpha_0,c$ 及整数 $k_0$，在
$$
 w_{\min}\ge\alpha^L,\qquad
 \sum_{j\ne i:\ r_{ij}\ge\delta}r_{ij}^2\le H_0\quad(\forall i),
 \qquad \lambda_{\min}(R_S)\ge\kappa\quad(1\le|S|\le k_0) \tag{1}
$$
下，若 $0<\alpha\le\alpha_0$，则
$$
 \boxed{\quad
 F:=\Pr\{\exists C\ne\varnothing:\ p_i\le t(C)\ (i\in C)\}
 \le\alpha-c\,\Phi^{-1}(1-\alpha/2)^2\sum_{i<j}t_it_j\rho_{ij}^2 .
 \quad} \tag{2}
$$
沿 (1) 下的 $\alpha\downarrow0$，275 式 (3) 的带并事件展开同样成立。等号 $F=\alpha$ 当且仅当 $R=I$。允许在使用 (1) 之前先把绝对相关为 1 的项合并。原问题中有 $n\le\alpha^{-L}$ 项时，把每组完全重复或反号项合并为一项，其权重为组人数除以 $n$，必有第一项条件。其余两个条件只在合并后检查。于是，若这两项也满足，就得到标准等权规则 $\Pr(\exists k:p_{(k)}\le k\alpha/n)\le\alpha$。

可以取任意固定的 $L$，不再要求 $L<2$。常数可随 $L$ 变化，不可固定 $\alpha$ 再令 $L\to\infty$。这是关于同时检验的规模与不等权重的结论，没有给出可使用的起始水平。任意相关的等权情形仍见 [267](../262-267/267-two-pass.md)。

## 2　截断引理

沿用 [268](../268-276/268-light-mass.md) 的记号，$I_S$ 是只允许使用集合 $S$ 内下标的拒绝指示，$B_T=\sum_{S\subseteq T}(-1)^{|T|-|S|}I_S$。对任意给定 $M>0$，在 (1) 下适当选取 $K,k_0,\delta$ 后，对任意至多四次的单项式 $P$ 有
$$
 \left|\mathbb E P(Z)\left[I_{[m]}-\sum_{|T|<K}B_T\right]\right|
 \le C\alpha^M. \tag{3}
$$
允许常数 1。$K$ 的选择还允许任意固定下限。下面证明此式。

把可用下标指示写为 $u$，方括号是 268 的算子 $\mathcal R_K$ 作用于 $I$。它对布尔立方体上的单项式给出 0 或 1，只有至少涉及 $K$ 个不同变量时给 1。因此低次多项式被消掉，其他多项式可用系数绝对值之和控制。对任意函数有粗界 $C_K m^K\|\cdot\|_\infty$。记 $U=1+L$，采用 [281](281-query-sums.md) 中的 $g,f_0,\epsilon$ 及 277 中的 $h,n$，此处 $n$ 是粗档数。依次选整数
$$
\begin{aligned}
 & K>2+4UH_0,\qquad
 \min(f_0(K/2),hK/2)>M+2,\\
 & Q=M+LK+3,\qquad
 \min(f_0(D_0/2),hD_0/2)>Q,\qquad f_0(a_0)>2Q,\\
 & P_0=5U(D_0+1),\quad
 f_0(\lfloor(J-1)/2\rfloor)>2Q+U+P_0,\\
 & N=a_0Jn(1+2J)^n,\qquad k_0=a_0+N+D_0+J+5 .
\end{aligned}
$$
再取 $C_0^2/2>2Q+Lk_0+P_0+U+1$，取 $k_0\delta\le\epsilon/8$。后文可进一步减小 $\delta$，始终对最终阈值使用行条件。

先假设全阵正定。按 281 第 2 节只保留 $|A|\le a_0$ 的分类，带 $\psi_A\chi\chi_0$。所舍部分按该篇式 (2)、Cauchy 不等式、$P$ 二阶矩有界及 $m^K\le\alpha^{-LK}$，应用 $\mathcal R_K$ 后贡献至多 $C\alpha^{Q-LK}$。保留部分用 277 第 2 节，只有主项组成的链。每条链的可用因子是末项中各 $u_i$ 的乘积，其余外项用可用集 $S$ 进入移动门槛。先固定 $u$，在光滑分类积分中将外项质量乘 $\lambda$，用 279 第 1 节的光滑性，在 $\lambda=0$ 展开至 $D_0-1$ 次，最后取 $\lambda=1$。

对 $r$ 次项，用 [280](280-query-derivatives.md) 的递推。含 $a$ 个主项的分类所给多项式次数至多 $a+r$。$a+r<K$ 时贡献为零。其余按 281 式 (3) 的系数绝对值之和，用 $v$ 表示插入位置数。因为
$$
 (a+v)+(r-v)_+\ge a+r\ge K ,
$$
有 $f_0(a+v)+h(r-v)_+\ge\min(f_0(K/2),hK/2)>M+2$。对 $D_0$ 次积分余项，只用统一的函数值界，再用 $\mathcal R_K$ 粗界。此时同一指数至少为 $\min(f_0(D_0/2),hD_0/2)>Q$，可抵消 $\alpha^{-LK}$。若有导数击中两个额外截断，281 第 3 节给出的两种指数都大于 $2Q$。固定次数的对数幂和有限的求和不影响 (3)。此处“统一”是对每个固定 $u$ 先求期望，再用与 $u$ 无关的界，无需对所有 $u$ 的样本最大值求期望。

最后，$R_\zeta=(1-\zeta)R+\zeta I$，$0<\zeta<1$，仍满足 (1)。只有相关绝对值减小，任何主子阵的谱下界仍成立。对每个固定系统可取 $Z_\zeta=\sqrt{1-\zeta}\,Z+\sqrt\zeta\,Y$，其中 $Y$ 独立标准高斯。拒绝指示的不连续点在有限个边际门槛上，概率零，单项式一致可积。故令 $\zeta\downarrow0$ 得到原阵的 (3)。这一步无需对奇异矩阵上的边界积分直接求导。

## 3　由截断到严格余量

取 $M=8L+10$，必要时进一步减小 $\delta$ 以满足 [270](../268-276/270-weak-coefficients.md) 的两节及 [273](../268-276/273-chain-exponents.md) 的第 3 节，包括 $UK^2\delta\le1/2$ 和 $\delta<1/(2\sqrt U)$。这些后续论证只用 $t_i\ge\alpha^{1+L}$、$m\le\alpha^{-L}$、$\sum t_i=\alpha$ 和相关结构。270 的弱相关估计可用当前 $\epsilon$，因 $3(1-U\epsilon)>2$。令 $D_2$ 为保留原质量的逐对余量之和。对 $\mu=\max_{i\ne j}r_{ij}\ge\alpha^{L+1}$，由 273 式 (4)，$D_2\ge c\,\Phi^{-1}(1-\alpha/2)^2\alpha^{4+4L}$，所以 (3) 的余项为 $o(D_2)$。若 $0<\mu<\alpha^{L+1}$，按 [271 第 3 节](../268-276/271-weak-expansion.md) 从独立点求两次协方差路径导数，使用 (3) 允许的多项式插入，得余项至多 $C\mu^2\alpha^{M-6L}=o(D_2)$。若无相关边，独立等号直接成立。

余下 $|T|<K$ 的有限阶系数，逐字使用 273 的非连通集合求和及 [274](../268-276/274-hub-correction.md) 的连通集合公式。令 $x_i=\log(t_i)/\log\alpha$，$\lambda_*=\kappa/(2-\kappa)$，
$$
 A_i=\{j:x_i>x_j,\ r_{ij}\ge1/(2\sqrt U),\
 (\sqrt{x_j}-r_{ij}\sqrt{x_i})_+^2/(1-r_{ij}^2)\le\lambda_*/2\}.
$$
将这些边对应的无序对记为 $\mathcal A$，令 $P_{ij}=t_i+t_j-\mathbb E I_{\{i,j\}}$。合并结果为
$$
 \alpha-F=\sum_{i<j:\ \{i,j\}\notin\mathcal A}P_{ij}
 +\sum_i\Pr\big(\{p_i\le t_i\}\cap\bigcup_{j\in A_i}\{p_j\le t_j\}\big)
 +o(D_2).
$$
因 $|A_i|\le4UH_0$，每个并事件至少为各交概率之和除以 $4UH_0$，274 式 (3) 又可将这些交概率换成相应的 $P_{ij}$，误差为 $o(D_2)$。故 $\alpha-F\ge D_2/(4UH_0)-o(D_2)$。由 273 式 (4) 得 (2)。

## 4　多出的情形

沿 [275 第 5 节](../268-276/275-overlap-unions.md) 的例子，取 $R=S_N\otimes\bigl(\begin{smallmatrix}1&9/10\\9/10&1\end{smallmatrix}\bigr)$，$S_N$ 为负单纯形相关矩阵。现在令 $N=\lfloor\alpha^{-4}/4\rfloor$，一项复制 $2N$ 次，其他 $2N-1$ 项各取一次。$L=4,\ H_0=1,\ \kappa=1/20$ 时 (1) 最终成立，合并后 $m w_{\max}\sim N$，超过先前允许的任何固定 $\alpha^{-\gamma}$，$\gamma<2$。这是范围比较，未给出 $0.05$ 等固定水平的保证。

## 5　复核入口

* [277](277-insertions.md) 与 [278](278-moving-boundaries.md) 分别控制连续插入次数、给定回归残差后满足门槛等式的解数。前者按绝对质量分档，后者必须相对于所在查询的参考值分档。[程序](../checks/audit_query_geometry.py) 和[记录](../results/query-geometry-checks.txt)核查有限的集合恒等式、每次插入所增加的相邻间隔及部分参数选择。它们没有证明解数界。
* [279](279-query-calculus.md) 与 [280](280-query-derivatives.md) 用有序的基数求导，保留成员跳动所产生的项。[有理数程序](../checks/audit_query_derivatives.py)和[记录](../results/query-derivatives-checks.txt)用分布函数为 $p^d$ 的独立外项，将全部子集门槛切成格，逐格积分。查询上的 $q^k$ 可由独立幂分布积分指示或点质量得到。对给定有序仿射路径，279 第 1 节的矩形链保证次数至多是各 $d$ 和各 $k$ 之和，所以可用有理数插值取导数。检查涉及跳点速度、外项的分布导数、插入积分和布尔多项式的消去。没有用这些例子代替一般高斯回归下的积分分部。
* [281](281-query-sums.md) 的求和先固定主项，再使用插入项的权重。特别要复核截断导数的代价、点质量转普通概率时的额外条件，以及导数次数和实际使用的子阵大小是否按正确顺序确定。

这六篇尚未经过独立审查。复算只覆盖上述有限内容。
