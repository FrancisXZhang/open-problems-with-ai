# 626　从一个临界分块到另一个临界分块的精确递推

2026-12-14。解析证明草稿，待独立复核。研究 [625](625-endpoint-exclusion.md) 留下的正参数情形。取 $A,c>0$，$H=A+c$，$g_s=g_s(1)=(2\pi)^{-1/2}e^{-s^2/2}$。记 $Q(A,c;\nu)$ 为 [624](624-bridge-comparison.md) 中的 $\Psi$ 或 $\Xi$。这里 $\nu$ 可以是任意随机概率测度，期望测度为均匀分布。给定 $\nu$，独立于桥抽 $p\sim\nu$。定义
$$
 \nu_t^+=\frac{A\nu+t\delta_p}{A+t},\qquad
 Q^+(t)=Q(A+t,c;\nu_t^+).
$$
在 $Q^+(t)$ 中对 $\nu,p$ 和新桥都求期望。强化的是一个从 $\nu$ 抽来的 p 值，不能把它换成一个与 $\nu$ 独立的均匀变量。

**递推式。** 对两种 $Q$ 分别有
$$
 \boxed{\quad
 Q(A,c;\nu)=\int_0^\infty e^{-Ht-t^2/2}
     \left[w_0(t)Q(A,c+t;\nu)+w_1(t) Q^+(t)\right]dt .
 \quad} \tag{1}
$$
权重为
$$
 \begin{array}{c|cc}
 Q&w_0(t)&w_1(t)\\ \hline
 \Psi&c+t&A\\
 \Xi&c(H+t)/H&A(H+t)/H .
 \end{array}
$$
每一行权重和都是 $H+t$，整个积分是概率平均。

## 1　有限表的两个核

先固定 $d$ 个 p 值和正参数 $a_i$，$\sum_i a_i=A$，$\nu=\sum_i a_i\delta_{p_i}/A$。暂不对 p 值积分。记
$$
 y=1-\sum_i v_i,\qquad
 B_p(v)=\frac{ \mathbf1_{\{\text{原表按质量 }v\text{ 接受}\}}}{y}.
$$
由 [617](617-bridge-maximum.md)，$\Psi$ 对应 $\int K_{a,c}(v) B_p(v)\,dv$，$\Xi$ 对应 $\int P_{a,c}(v) B_p(v)\,dv$。对确定的 p 值同样成立，允许并列。这里先取正的 p 值，后续边际连续时几乎必然满足。两核分别为
$$
 K_{a,c}=\frac{g_c(y)\prod_i f_{a_i}(v_i)}{g_H},\qquad
 P_{a,c}=\frac{f_c(y)\prod_i f_{a_i}(v_i)}{H g_H}.
$$
这里带自变量的 $f_s(x),g_s(x)$ 如 [615](615-critical-density.md)。

对 $u,s>0$ 有
$$
 \int_0^\infty f_{s+t}(u)\,dt=g_s(u),\qquad
 \int_0^\infty(s+t)g_{s+t}(u)\,dt=u g_s(u).
$$
于是将 $K_{a,c}$ 乘 $1=y+\sum_i v_i$，逐项使用两式，得到
$$
 g_H K_{a,c}=\int_0^\infty g_{H+t}
 \left[(c+t)K_{a,c+t}+\sum_i a_i K_{a+t e_i,c}\right]dt. \tag{2}
$$
对 $P$，所有坐标都用 $f$，故
$$
 H g_H P_{a,c}=\int_0^\infty (H+t)g_{H+t}
 \left[c P_{a,c+t}+\sum_i a_i P_{a+t e_i,c}\right]dt. \tag{3}
$$
两式对密度逐点成立。乘 $B_p$ 积分，用非负性换序，再用按 $a_i/A$ 抽取第 $i$ 项，得到 (1)。即使 $B_p$ 无界，这里也不需额外的换序假设。

## 2　允许一般随机测度

给定 $\nu$ 后独立抽取 $d$ 个 p 值，参数均为 $A/d$。经验测度几乎必然趋于 $\nu$。被强化项按交换性可取第一个，故强化后的经验测度也几乎必然趋于 $\nu_t^+$，每个确定 $t$ 都成立。两种测度的期望始终均匀。由 [624 第 1 节](624-bridge-comparison.md) 有相应的数值收敛。

为核对无穷积分的支配，去掉接受指示后 $\Psi$ 至多 $(A+c)/c$。对 $\Xi$ 用 $K$ 的余量密度和 $f_c(y)=c g_c(y)/y$ 得
$$
 \Xi\le\frac{c}{H}\mathbb E_K(1/y^2)
 =\mathbb E_P(1/y)=\frac{H}{c}+\frac{A}{H c^2}.
$$
确实，$P$ 下余量边际为 $f_c(y) f_A(1-y)/f_H(1)$，对归一化等式关于 $c$ 求导即可。$c>0$ 时端点指数衰减保证可求导。两个输入 $(A,c+t),(A+t,c)$ 对应的上界对固定 $A,c$ 都至多线性增长。支配收敛给出 (1)。

## 3　为什么强化后仍可用于高斯问题

若 $\nu=\nu_\mu$，给定公共高斯序列 $Y$ 后按 [621 式 (1)](621-bridge-compactness.md) 生成 $p$。先抽 $x\sim\mu$，再抽独立正态 $N$。给定 $x$，在公共空间添一坐标，把原 $u$ 嵌入为 $(u,0)$，新项对应单位向量
$$
 e_x=(x,\sqrt{1-\|x\|^2}).
$$
令 $\widetilde\mu$ 为原测度的嵌入，则给定 $x$ 后 $\nu_t^+$ 的分布对应
$$
 \mu_{x,t}=\frac{A\widetilde\mu+t\delta_{e_x}}{A+t}.
$$
新增公共正态就是 $N$，原来的其余噪声保持独立。由此
$$
 Q^+(t)=\int Q(A+t,c;\nu_{\mu_{x,t}})\,d\mu(x).
$$
若 $\|x\|<1$，直接在原来的 $x$ 处增加测度质量会重新抽剩余噪声，无法保证强化同一个 p 值。

## 4　在正参数极小点

假设 $b(A)<1$，取 [625](625-endpoint-exclusion.md) 的一个最小元 $(c,\nu_\mu)$，则 $c>0$ 且 $\Xi=\Psi=b(A)$。因为 $\Psi(A,c+t;\nu_\mu)\ge b(A)$，且 $t\to\infty$ 时该值趋于 1，由 (1) 的第一行
$$
 \int_0^\infty A e^{-Ht-t^2/2}
       [b(A)-\Psi^+(t)]\,dt
 =\int_0^\infty(c+t)e^{-Ht-t^2/2}
       [\Psi(A,c+t;\nu_\mu)-b(A)]\,dt>0 .
$$
所以存在一个 $t>0$，并且有正测度的 $x$，在**保持 $c$ 固定**时强化这个方向会给出严格更低的比值。原方向有限且都是单位向量时，甚至不需要新增方向。

这不与最小性矛盾，因为强化后的规模为 $A+t$。[下一篇](627-first-reinforcement.md)将先后多次只增加 $c$ 的项一次求和，给出一个有界步长的结论。
