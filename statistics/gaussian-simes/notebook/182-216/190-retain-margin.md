# 190　把局部规则节省的份额保留到三重对数上界中

2026-12-13。局部推导草稿，未独立复核。使用 [176](../142-181/176-band.md)、[188](188-records.md)、[189](189-log-scales.md)。把最大成功集按质量分成两段。同一参考项在两段的预算由同一残差事件分开。

## 1　记号和结论

取 $m$ 项任意正权重，合计 1。用 $G,T,z(t),B=1/\alpha$ 如 188。设 $a=G^{-1}(\alpha)$，$U_*=\alpha^{-1/6}$，$L_*=T(U_*)$。以下只在充分小的 $\alpha$ 下讨论，门槛为绝对常数。令
$$
L=\log(m/\alpha^2),\quad
N=1+\left\lceil\log_2(2(1+L))\right\rceil,\quad
S=2+\log B+\log N .
$$
预先选定一部分下标 $I$。对每个 $i\in I$ 使用 176 的局部规则，斜率下界可分别选择 $c_i\in(0,1]$。记首次成功位置 $X_i$，局部节省的条件份额 $\Delta_i\in[0,1]$，$D_i=E\Delta_i$，首次成功前的额外份额 $C_i$，定义详见 176 第 1 节。注意 $X_i$ 是残差的函数，不是原始投影 $Z_i$。将证明存在绝对常数 $K$ 使
$$
\boxed{\quad
\frac{F}{\alpha}\le1+K(\alpha S)^{1/3}
-\sum_{i\in I}w_i\left[D_i-E C_i-P\{T(X_i)>L_*/4\}\right] .
\quad} \tag{1}
$$
也可以将 $S$ 换为 $2+\log B+\sum_i w_i\sum_H W_H\log(1/W_H)$，其中 $H$ 是对第 $i$ 行非零且小于 1 的绝对相关按所有二倍区间作的分组。此时不需限制 $m$，但这个量也可能很大。

## 2　较大成功集合

对 $i\notin I$ 同样定义局部规则，斜率下界取 $c_i=U_*^{-2}$。对每个 $i$，在给定残差后，$x=|Z_i|$ 仍有尾函数 $G$。将原检验最大成功集合的质量记为 $q$，没有成功则取零。

暂取 $\ell\in[L_*/4,L_*/2]$，$U=z(\ell)$，$q_0=G(U)/\alpha$。充分小的 $\alpha$ 下 $U>a$。在 $q\ge q_0$ 上仍按 176 用 $w_i/q$ 分摊。固定残差后，第 $i$ 项的贡献除以 $\alpha w_i$ 即
$$
\int_{\{x:\ i\text{ 入选},\ q\ge q_0\}}
\frac{2\phi(x)}{\alpha q}\,dx .
$$

在 $x\ge X_i$ 的部分，若 $X_i\le U$，用局部质量作分母得到上界 $1-\Delta_i$，因为原规则允许全部局部成功。若 $X_i>U$，用 $q_0$ 作分母，得到上界 $G(X_i)/G(U)$。故对残差取期望，上界为
$$
P(X_i\le U)-E[\Delta_i\mathbf1_{\{X_i\le U\}}]
+E[e^{\ell-T(X_i)}\mathbf1_{\{T(X_i)>\ell\}}] . \tag{2}
$$
对 $i\in I$，负项可上界为 $-D_i+P(T(X_i)>L_*/4)$。其余下标直接略去负项。将 $\ell$ 在指定区间上作均匀平均，(2) 末项至多为 $4/L_*$，因为对固定 $v$ 有 $\int_{-\infty}^v e^{\ell-v}\,d\ell=1$。

在 $x<X_i$ 的部分，对 $i\in I$，期望至多为 $E C_i$。对 $i\notin I$，先只看 $x\le U_*$。依 176 式 (5) 证明中截断点以内的估计，期望至多为
$$
K\alpha(1+U_*^2)/c_i\le 2K\alpha^{1/3}.
$$
若局部规则包含全部项，用其式 (4) 也给出同阶上界。$x>U_*$ 时改用 $q\ge q_0$，积分至多为 $G(U_*)/G(U)\le e^{-L_*/2}$。因为 $T(u)\ge u^2/2$，$1/L_*$ 和 $e^{-L_*/2}$ 都是 $O(\alpha^{1/3})$。

## 3　较小成功集合

若 $0<q<\alpha/m$，则成功成员都满足 $w_j<\alpha/m$。按 189 第 4 节，这种情况的概率至多 $e\alpha^2$。

对于 $\alpha/m\le q<q_0$，在 188 中取所有满足这个质量条件的非空子集档位，故 $\ell<t_k\le L$。若无这样的档，$J_i$ 都取零。记这部分事件为 $A_{\rm small}$，则
$$
(1-\epsilon/2)P(A_{\rm small})/\alpha
\le\sum_i w_i E[J_i\mathbf1_{A_{\rm small}}].
$$
在 $A_{\rm small}$ 上，若 $X_i\le U$，必有 $x=|Z_i|<U$。否则局部规则在 $U$ 已成功且质量至少为 $G(U)/\alpha=q_0$，在 $x$ 仍成功，原最大质量不可能小于 $q_0$。这一推论不要求 $i$ 是原最大集合成员。因此
$$
E[J_i\mathbf1_{A_{\rm small}}]\le E[J_i\mathbf1_{\{X_i>U\}}]+E[J_i\mathbf1_{\{x<U\}}] . \tag{3}
$$
第一项正好适用 189 式 (2)，因为 $X_i$ 只依赖残差。第二项直接估计。若 $s=T(x)<\ell<t_k$，则
$$
e^{t_k} f_{t_k}(x)\le e^{t_k-(t_k-s)/\delta}
\le e^{\ell-(\ell-s)/\delta}.
$$
右侧对 $0\le s<\ell$ 乘 $e^{-s}$ 积分至多为 $\delta/(1-\delta)$。它对所有高度和档位共同成立。

取 $\delta=\epsilon=(\alpha S)^{1/3}\le1/2$。将 (3) 加权求和并除以 $1-\epsilon/2$，得到
$$
P(A_{\rm small})/\alpha
\le\sum_i w_i P(X_i>U)+K(\alpha S)^{1/3}. \tag{4}
$$
与 (2) 相加，两个不同方法用掉的主要预算恰为 $P(X_i\le U)+P(X_i>U)=1$。最后对 $\ell$ 取平均，合并小误差得 (1)。若 $\alpha S>1/8$，利用 $F/\alpha\le e$ 和 $D_i\le1$ 加大绝对常数即可。使用 189 第 4 节的逐行分组界，得到 (1) 后所述另一种版本。

这个比较没有假设两种档位之间相互独立。先划分原最大成功集合，再在较小集合事件上估计全部软门槛得分，是 (3) 成立的关键。
