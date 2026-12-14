# 628　把临界模型中的超额变成已知项数的等权反例

2026-12-14。解析证明草稿，待独立复核。[616](616-critical-test.md) 从一个有限严格反例构造一个临界模型。本篇给出反方向的大小估计，允许 [621](621-bridge-compactness.md) 的任意极限测度，以及 [620](620-endpoint-example.md) 出现的零端点。

## 1　结论

记 $F_{n,R}(\beta)$ 为普通 $n$ 项等权双侧高斯 Simes 拒绝概率，写
$$
 D_n=\max_{R,\,0\le\beta\le1}(F_{n,R}(\beta)-\beta).
$$
$R$ 遍历半正定相关阵。由耦合半正定平方根、单项 p 值连续分布及紧性，最大值存在。水平 0 和 1 的超额均为零。

固定 $A>0$，若有 $c\ge0,\mu$ 使 $\Psi(A,c;\nu_\mu)\le1-d$，其中 $0<d<1$，设
$$
 \gamma=\frac{d^2}{4A^2+2d}.
$$
则
$$
 \boxed{\qquad
 n\ge\left(\frac{80(1+A)}{\gamma^2}\right)^2
 \quad\Longrightarrow\quad D_n\ge\gamma/2 .
 \qquad} \tag{1}
$$
若已知 $c>0$，还可以把 $\gamma$ 直接取为 $dc/(A+c)$。结论适用于每个达到指定大小的整数 $n$，不要求 $n$ 是某个未知表大小的倍数。下述抽样只用于证明存在性，最终的相关矩阵和水平都是确定的。

## 2　给定质量，只保住一个成功集

先取有限原表，参数 $a_i>0$ 合计 $A$，先设 $c>0$，$H=A+c$。用 [616](616-critical-test.md) 的 $P_{a,c}$ 密度独立抽取质量 $v$，总质量 $T$。给定质量后，独立于 p 值，按 $v_i/T$ 有放回地抽 $n$ 次下标。每次使用被抽到的**同一个** p 值。水平取 $\beta=\min(1,T+\epsilon)$，$0<\epsilon<1$。给定 $v$ 和所抽下标后，这就是一张等权高斯表，允许多次复制。

若原表按 $v$ 拒绝，按预定次序选一个成功集 $S$，记 $s=v(S)>0$。这一步用于分析，所抽下标的分布不使用 $S$。若 $\beta<1$，落在 $S$ 的抽次为二项计数 $K$，均值 $ns/T$。只要 $\beta K/n\ge s$，抽样表也拒绝。由二项下尾界，
$$
 \Pr(\beta K/n<s\mid v,\text{原数据})
 \le\exp\!\left(-\frac{ns}{2T}\frac{\epsilon^2}{\beta^2}\right)
 \le e^{-Ls},\qquad L=n\epsilon^2/2.
$$
所用下尾界可将 $e^{-\lambda K}$ 代入 Markov 不等式，取 $e^{-\lambda}=1-\epsilon/\beta$，再用 $u+(1-u)\log(1-u)\ge u^2/2$。若 $\beta=1$，新表一定拒绝。

在所选 $S$ 内按 $v_i/s$ 分摊误差，利用 $p_i\le s$ 和 $v_i\le s$。逐样本有
$$
 \mathbf1_{\{\text{原表拒绝}\}}e^{-Ls}
 \le\sum_i\frac{v_i e^{-L p_i}}{\max(v_i,p_i)}. \tag{2}
$$
左边在没有成功集时定义成零。由此无需对所有子集并集估计，也无需方向之间有正间隔。

## 3　对质量取平均，消去原表大小

在 (2) 中先对 p 值取期望，右边得到
$\sum_i v_i\int_0^1 e^{-Lx}/\max(v_i,x)\,dx$。
再如 [627 第 2 节](627-first-reinforcement.md)，按 $v_i$ 加权后对递减函数取期望，可放大为使用 $U_0=N^2/(H^2+N^2)$ 的值，$N$ 为标准正态。注意
$$
 \begin{aligned}
 \mathbb E\frac1{\max(U_0,x)}
 &\le 1+\mathbb E\min(H^2/N^2,1/x)\\
 &\le 1+\sqrt{2/\pi}\int_0^\infty\min(H^2/z^2,1/x)\,dz
 =1+2\sqrt{2/\pi}\,H/\sqrt x .
 \end{aligned}
$$
由于 $\sum_i\mathbb E_P v_i=A/H$，总误差至多
$$
 \frac A H\int_0^\infty e^{-Lx}(1+2\sqrt{2/\pi}\,H/\sqrt x)\,dx
 =\frac{2A}{Hn\epsilon^2}+\frac{4A}{\epsilon\sqrt n}.
$$
水平上升至多 $\epsilon$，而 $\mathbb E_P(F(v)-T)=c(1-\mathcal B_R(a,c))/H$。于是
$$
 D_n\ge \frac{c}{H}(1-\mathcal B_R(a,c))
       -\epsilon-\frac{2A}{Hn\epsilon^2}-\frac{4A}{\epsilon\sqrt n}. \tag{3}
$$
这里 $D_n$ 是对确定矩阵取的最大值，当然不小于随机选择矩阵和水平得到的平均超额。

对一般 $\mu$ 按 [625 第 1 节](625-endpoint-exclusion.md) 先独立抽任意多的原方向，按等参数取平均。在固定 $A,c>0$ 下，由 [624 第 1 节](624-bridge-comparison.md) 收敛，得
$$
 \boxed{\quad D_n\ge\frac c{A+c}(1-\Psi(A,c;\nu_\mu))
 -\epsilon-\frac{2A}{(A+c)n\epsilon^2}-\frac{4A}{\epsilon\sqrt n}.\quad} \tag{4}
$$
原方向的数目在取极限时增大，抽取的最终项数 $n$ 保持固定。

## 4　端点与常数

若起始 $c$ 很小或为零，令 $c'=c+d/(2A)$。由 [617 式 (3)](617-bridge-maximum.md) 的非负积分，
$$
 \Psi(A,c';\nu_\mu)\le e^{d/2}(1-d)\le1-d/2.
$$
最后一个不等式用 $e^{d/2}\le1/(1-d/2)$。因此
$$
 \frac{c'}{A+c'}(1-\Psi(A,c';\nu_\mu))
 \ \ge\ \frac d2\,\frac{d}{2A^2+d}=\gamma .
$$
在 (4) 中使用 $c'$，取 $\epsilon=\gamma/4$。若 $n$ 如 (1)，则最后两项之和至多
$$
 \frac{32}{n\gamma^2}+\frac{16A}{\gamma\sqrt n}
 \le \gamma^2/200+\gamma/5<\gamma/4 .
$$
这证明 (1)。已知 $c>0$ 时可省去移动参数的一步，直接使用 $dc/(A+c)$。

## 5　能检验什么

若已证明某个满足 (1) 的 $n$ 有 $D_n<\gamma/2$，则 [622](622-critical-minimum.md) 的 $b(A)>1-d$，并且所有较小的规模也适用。由于 $b(A)$ 的下确界可达，此处确实有严格不等号。这是从一个有限项数的全局上界到一整段临界问题的推论。所需项数很大，尚未得到该项数的上界证明。也没有把所有 $A$ 和任意小 $d$ 化为单个有限问题。

[下一篇](629-finite-grid.md)进一步把给定 $A,d$ 时所需检验的相关阵和水平离散化。
