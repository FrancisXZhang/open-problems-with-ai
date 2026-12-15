# 987　正态尾部内无法分开的方向

2026-12-15。解析证明草稿，待独立复核。沿用 [983](983-exterior-window.md)、[984](984-pair-constant.md)。考察 $\alpha\to0$ 的序列，每个系统任选一组 $B$。设组大小固定，$u_i\to u_i^*\ge\eta>0$。将高斯坐标表示为同一标准高斯向量在若干单位方向的投影。对双侧 p 值可以任意调号，故采用无向直线之间的夹角
$$
                  \theta_{ij}=\arccos|\rho_{ij}|\in[0,\pi/2].
$$
它满足三角不等式，因可调号使两个端点同中间方向均成锐角或直角，再用球面距离的三角不等式。取子列使所有 $a\theta_{ij}$ 在 $[0,\infty]$ 有极限，其中 $a=z_t$，$t=h(B)$。

## 1　按有界的尺度分组

定义 $i\sim j$ 当且仅当 $a\theta_{ij}$ 有界。这是等价关系，等价类写成 $C$。对不同类的 $i,j$，任意固定 $K>0$ 下
$$
                  \Pr(p_i,p_j\le Kt)=o(t). \tag{1}
$$
确实，事件要求某个带符号的两项之和至少为 $2z_{Kt}$。按这个和的方差界，概率至多 $4\bar\Phi(\sqrt{2/(1+|\rho_{ij}|)}\,z_{Kt})$。它除以 $t$ 趋零，因为 $z_{Kt}=a+O_K(1/a)$，且 $a^2(1-|\rho_{ij}|)\to\infty$。

令 $F_A$ 表示只在 $A\subseteq B$ 内用原质量 $tu_i$ 检验、有成功集的概率，不带任何外部数据。由 (1)，
$$
                     F_B=\sum_C F_C+o(t).
$$
因为若只有一个类出现 $p_i\le t$，则所有成功集只能来自这个类。另一方面在 [983 式 (3)](983-exterior-window.md) 的 $\mathcal E$ 上，$Q(h(S))$ 同 $h(S)$ 的差至多 $\varepsilon t$。对有限多个非空 $S$ 和坐标用均匀边际，各门槛改变过线判定的总概率为 $O_d(\varepsilon t)$。有入选项时本组份额与 1 的差至多 $\varepsilon/\eta$，而入选概率至多 $d(1+\varepsilon)t$。在 $\mathcal E^c$ 上直接用 [983 式 (1)](983-exterior-window.md)。故
$$
              \mathbb E H_B=F_B+o(t)=\sum_C F_C+o(t). \tag{2}
$$

## 2　一个类的极限

在 $C$ 内任选锚点 $X=Z_{i_0}$。调号使每个 $r_i=\operatorname{Corr}(Z_i,X)$ 非负，写
$$
               Z_i=r_i X+\xi_i/a .
$$
高斯向量 $\xi$ 与 $X$ 独立，协方差有界，因为 $a^2(1-r_i^2)$ 有界。再取子列使协方差收敛，用同一标准高斯向量乘协方差的非负平方根耦合，得 $\xi_i\to\xi_i^*$ 几乎处处。令 $v_i=\operatorname{Var}\xi_i^*$，则 $a^2(1-r_i)\to v_i/2$。

由整体反号对称性，以 $X>0$ 的半正态分布积分即可。代 $X=a+x/a$。固定 $x$ 时
$$
 \frac{g(a+x/a)}{at}\longrightarrow e^{-x},\qquad
 \frac{p_i}{t}\longrightarrow
 \exp(-x-\xi_i^*+v_i/2)=e^{-x}/L_i,\qquad L_i=\exp(\xi_i^*-v_i/2).
$$
令 $u^*(S)=\sum_{i\in S}u_i^*$。成功事件的极限为
$$
 e^{-x}\le W_C,\qquad
 W_C=\max_{\varnothing\ne S\subseteq C}u^*(S)\min_{i\in S}L_i .
$$
给定极限高斯向量，边界只有一个 $x$，故即使有完全重复的项，也能在每个有界 $x$ 区间用支配收敛。

两端截断可统一去掉。$x>K$ 的贡献除以 $t$ 后至多 $G(a+K/a)/t$，极限为 $e^{-K}$。$x<-K$ 时成功要求某个 $|Z_i|\ge a$ 且 $|X|<a-K/a$。条件于 $Z_i$，将 $X$ 乘以 $Z_i$ 的符号，它的条件均值至少 $r_i a\ge a-C_0/a$，标准差至多 $C_0/a$，其中 $C_0>0$ 固定。对 $K>C_0$ 该事件概率至多 $|C|t\,\bar\Phi((K-C_0)/C_0)$，零方差时直接为零。因此
$$
       \lim F_C/t=\mathbb E\int_{\mathbb R} e^{-x}\mathbf1_{\{e^{-x}\le W_C\}}\,dx
                 =\mathbb E W_C . \tag{3}
$$

## 3　等号在什么地方丢失

逐点 $W_C\le\sum_{i\in C}u_i^* L_i$。因权重严格正、$L_i>0$，达到等号必须选全类，且所有 $L_i$ 相等。又 $\mathbb E L_i=1$，锚点 $L_{i_0}=1$ 恒成立。若此类中有一对满足
$$
                      0<\lim a\theta_{ij}<\infty ,
$$
则由三角不等式，至少一项至锚点的缩放角有正极限，其 $v_i>0$。故 (3) 严格小于 $u^*(C)$。将所有类相加，由 (2) 得
$$
           \lim (t-\mathbb E H_B)/t>0. \tag{4}
$$
这里是沿选定子列的严格正数。它允许随子列而变。因为 $ta^2\to0$，这已足以支配 $t^2a^2$ 量级的下界。余下情形为每对的 $a\theta_{ij}$ 只趋于零或无穷，这时 (3) 的一阶极限全部取等号。
