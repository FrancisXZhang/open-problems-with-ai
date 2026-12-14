# 469　用首次越界控制带条件乘数的最大值

2026-12-14。解析证明草稿，待独立复核。接 [468](468-marked-slope.md)。这一篇从沿直线的导数估计得到概率界。对每个门槛分别用 Markov 不等式再相加会引入门槛总数。

## 1　要递推的量

沿用 [467 第 3 节](467-residual-scores.md) 的输入，$s\ge1$，当前门槛集 $\mathcal Z\subset[s,A s]$ 非空有限。设
$$
 U_{\eta,\lambda,L}(Y)=\max_{z\in\mathcal Z}
       \sum_i w_i f_{\eta,z}(\langle a_i,Y\rangle)
          \mathbb E_B\min\{L,m_\eta(P_iY)^\lambda\}.
$$
不截断时记 $U_{\eta,\lambda,\infty}$。这与 467 第 2 节只看外部各组的 $U_\eta$ 有区别。若当前组为空，约定得分为零。

对固定的 $A,p,\tau$ 和 $S_0\ge1$，令
$$
 \mathcal L(\eta,\lambda;S_0)
 =\sup \left\|\log(1+U_{\eta,\lambda,\infty})\right\|_2 ,
$$
上确界取所有允许的输入且 $1\le s\le S_0$。因为 $P_iY$ 与 $\langle a_i,Y\rangle$ 独立，由 467 式 (2)、(3) 对 $0<\lambda\le1/4$ 有
$$
 \mathbb E U_{\eta,\lambda,\infty}
 \le C_{A,p}\beta C_\eta(C_\eta+s^2).\tag{1}
$$
故对每个固定的 $S_0,\eta$，上确界有限。对数二阶矩有粗界 $\mathcal L\le C_{A,p}(1+\log C_\eta+\log S_0)$，直接对 $\Pr(\log(1+U)>t)\le\min(1,\mathbb E U/(e^t-1))$ 积分即可。

用 468 第 1 节的参数和式 (1) 的指数条件，但本篇先不要求 $s$ 很大。置 $\mathcal L'=\mathcal L(\eta',\nu;S_0)$。对 $L\ge e$ 和 $h\ge1$ 将证明
$$
 \boxed{\qquad
 \Pr(U_{\eta,\lambda,L}\ge h)
 \le \frac{C\epsilon^{-C}\beta}{\tau h}\,(1+\log L+\mathcal L') .
 \qquad}\tag{2}
$$
若 $s^2<C_0\epsilon^{-4}(1+\log L)/\tau$，这已由 (1) 得到。下文假设相反，因而可以用 468 的导数估计。

## 2　随机高度与参考项

记 $S_z$ 为 $U_{\eta,\lambda,L}$ 取最大值之前单个门槛的得分。按 $z$ 递增，取高度 $u\in[h/2,h]$ 时第一次 $S_z\ge u$ 的门槛。对固定样本，选中 $z$ 的高度长度为
$$
 A_z=\left(P_z-\max_{t<z}P_t\right)_+,\qquad
 P_z=\min\{h/2,(S_z-h/2)_+\},
$$
空最大值取零。令 $D_l(Y)=\mathbb E_B\min\{L,m_\eta(P_lY)^\lambda\}$，$J_l=\sum_z (2 A_z/h) f_{\eta,z}(\langle a_l,Y\rangle)$。如有越界 $U_{\eta,\lambda,L}\ge h$，则每个高度都选得到一档且该档得分至少为 $h/2$。从而
$$
 \tfrac h2\Pr(U_{\eta,\lambda,L}\ge h)
 \le\sum_l w_l\mathbb E[D_l J_l] .\tag{3}
$$

先去掉 $J_l$ 中 $x=|\langle a_l,Y\rangle|<3z/4$ 或 $x>2z$ 的项。因 $\sum_z 2A_z/h\le1$，只需估计这些项中单项函数的上确界。若 $x<3z/4$，由 $T(z)-T(x)\ge(z^2-x^2)/2$ 有 $T(z)-T(x)\ge c T(x)$，其中用了 $T(x)\le C(1+x^2)$ 及 $z\ge1$。若 $x>2z$，同理 $T(x)-T(z)\ge c T(x)$。因此由 467 式 (1) 的第一步，
$$
 f_{\eta,z}(x)\le e^{(1-c\epsilon)T(x)}
$$
对两种情况均成立。用 $T(x)$ 的单位指数分布和 $D_l$ 与 $x$ 的独立性，去掉部分对 $\mathbb E[D_l J_l]$ 的贡献至多 $C\epsilon^{-C}$。

## 3　积分时沿一条直线连接记录

所有 $D_i$ 都是偶函数，因为外部噪声联合中心对称，且外部得分同时翻号不变。故可将参考项翻正，写 $Y_x=V+x a_l$，其中 $V$ 为 $E'=E\cap a_l^\perp$ 上独立的标准高斯。记 $A_z(x),P_z(x)$ 在此直线上取值。$D_l(Y_x)=D_l(V)$ 不随 $x$ 改变。

在每个 $z$ 的积分中换元 $d=T(x)-T(z)$，$x_z=T^{-1}(T(z)+d)$，无定义的值略去。由于 $T(|\langle a_l,Y\rangle|)$ 服从单位指数分布，换元后的单项得分乘密度至多为
$$
 b_\eta(d)=\exp(-d+g_\eta(d)),\qquad
 \int_{\mathbb R}b_\eta(d)\,dd=\frac{1+\eta}{1-\eta}.
$$
固定 $d,V$，只列出 $A_z(x_z)>0$ 且 $3z/4\le x_z\le2z$ 的门槛 $z_1<\cdots<z_m$。置 $x_j=x_{z_j}$，它们递增。由 [188 式 (3)](../182-216/188-records.md) 的望远镜求和，
$$
 \sum_{j=1}^m A_{z_j}(x_j)
 \le h/2+\sum_{j<m}[P_{z_j}(x_j)-P_{z_j}(x_{j+1})]_+ .
$$
这是因为下一条记录要超过在新位置计算的上一档得分。计算 $A_{z_j}$ 时仍使用所有原始早档。空列表时左边为零。

对每一小段用 [468 式 (2)](468-marked-slope.md)。段内 $x\ge x_j\ge3z_j/4$ 且 $x\le2A s$，满足该式要求。各区间内部不交，$\sum_{j<m}\log(x_{j+1}/x_j)\le\log(8A/3)$。因此
$$
 \sum_j 2 A_{z_j}(x_j)/h
 \le C\epsilon^{-C}(1+\log Q(V)),\qquad Q(V)=1+L M(V)+W(V).
$$
式中 $M(V)$ 由 467 式 (1) 后的原始尾界控制，所以 $\|\log(1+M(V))\|_2\le C$。$W(V)$ 恰是 $E'$ 上输入的 $U_{\eta',\nu,\infty}$，其中保留当前组的部分权重，外部组的噪声仍在原环境空间中。故
$$
 \|\log Q(V)\|_2\le \log L+C+\mathcal L'.
$$
乘 $D_l(V)$ 取期望，应用柯西不等式及 467 式 (5)，再对 $b_\eta(d)$ 积分，得到
$$
 \mathbb E[D_l J_l]\le C\epsilon^{-C}(1+\log L+\mathcal L').
$$
这对每个参考项成立。代入 (3) 即得 (2)，在本节的大 $s$ 情形中甚至无需 $\tau^{-1}$。
