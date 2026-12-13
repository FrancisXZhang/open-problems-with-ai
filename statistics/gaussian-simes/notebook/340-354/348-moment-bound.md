# 348　用指数平均替代最大的相关系数

2026-12-13。局部解析草稿，待独立复核。以下接 [343](343-average-cutoff.md)，用 [347](347-pair-tail.md) 的单对余量，处理平均平方较大的另一段。

## 1　结论

固定 $0<a<1$，令 $m^{-10}\le\alpha\le a,\ t=\alpha/m,\ L=\log(1/t)$。置 $X_{ij}=L|\rho_{ij}|$ 对 $i\ne j$，$X_{ii}=0$，$X$ 表示从这 $m^2$ 项中均匀取一项，$v=\mathbb E X^2,\ Q(u)=\mathbb E e^{u X}$。取 343 的 $\eta>0$ 满足 $a e^{3\eta}<1,\ e^{2\eta}<2$。存在只依赖 $a$ 的常数 $D_*>0$ 使对充分大的 $m$，
$$
 v>L^{-24},\qquad Q(D_*\log L)\le e^\eta
 \quad\Longrightarrow\quad
 \alpha-F_R(\alpha)\ge(\gamma_a/2)t^2 L S_2 .\tag{1}
$$
这里 $S_2=\sum_{i<j}\rho_{ij}^2$，$\gamma_a$ 见 347 式 (1)。不再要求 $\max X_{ij}$ 有固定上界。

## 2　把复密度估计限制在实际所需的阶数

取 343 的常数 $C_H,C_J,C_K,C_0$ 及 $P=\log(L/v), H,J,K$。由 $e^x\ge x^2/2$，(1) 的假设给出 $v\le1$，故 $\log L\le P<25\log L$，$K\le C_2\log L$，其中 $C_2=25 C_K+1$。记 $r=\max_{i\ne j}|\rho_{ij}|$。从任一项 $e^{D_*(\log L)Lr}\le m^2 e^\eta$ 得 $r\le3/(D_*\log L)$。先令 $D_*$ 足够大，保证
$$
 Kr\le1/32,\qquad 6K\le D_*\log L .\tag{2}
$$

对 $2\le k=|I|\le K$ 写 $M_I=\sum_{i<j\in I}X_{ij}$。在 (2) 下，[341 式 (1)](341-support-variation.md) 仍成立，只需把两处 $e^{4M_I}$ 换成 $e^{6M_I}$。具体地，沿用该篇的 $\lambda=1/(32C_0)$ 和 $R_*=\max(1,\lambda k/M_I)$，$M_I=0$ 时直接取零贡献。复圆上的最大行绝对和满足
$$
 \max d_i\le kr+\lambda k/L\le1/16,\qquad
 \max d_i\le\sum_i d_i\le2(M_I+\lambda k)/L .
$$
第一式分别考虑 $R_*=1$ 和 $R_*>1$，后者每行的原始绝对和不超过 $M_I/L$。故 341 第 3 节的复密度界不变。梯度上界中原有的 $Ck/L$ 可替换为 $C(k+M_I)/L$，因为逆阵扰动的算子范数至多 $(\max d_i)/(1-\max d_i)$。额外因子 $1+M_I/k$ 至多 $e^{M_I}$，故用 $6M_I$ 的指数足够。第 4 节的解析消去和排名尾界不变，常数与 $D_*$ 无关。

[342 式 (2)](342-random-pairing.md) 的实密度界只需要 $kr\le1/32$。因 $Q(6K)\le e^\eta$，343 第 2、3 节的推导原样适用，
$$
 \alpha-F_R(\alpha)=\sum_{2\le|I|\le K}D_I(f_J)+o(\alpha^2 v/L).\tag{3}
$$
这里 $f_J$ 只检查前 $J$ 个排名的接受条件。

## 3　平方加权时仍保留原来的平均平方

给定 $D\ge2$，稍后选定。再取 $D_*\ge (D+6)(C_2+50)$。对 $2\le k\le K$ 有
$$
 \mathbb E[X^2 e^{(D+6)k X}]\le 2 e^k v .\tag{4}
$$
在 $X\le1/(D+6)$ 上，指数因子至多 $e^k$。在其余位置，由 $X\le L$，
$$
 X^2 e^{(D+6)k X}\le L^2 e^{-50\log L} e^{D_* (\log L) X}.
$$
取平均后这部分至多 $2L^{-48}=o(v)$。

对 342 式 (1) 取 $\psi(y)=y^k e^{6 k y}$。沿用该篇第 3 节，设 $Y$ 为 $\lfloor k/2\rfloor$ 个独立 $X$ 之和，以 $Y^{k-2}\le D^{-(k-2)}e^{D kY}$ 和 $Y^2\le k\sum X_j^2$ 估计。被平方的一项套 (4)，其余各项用 $Q((D+6)k)\le2$，得
$$
 \frac{k!}{m^k}\sum_{|I|=k}(M_I/k)^k e^{6M_I}
 \le 2 D^{-(k-2)}k^2 v e^k 2^{k/2} .\tag{5}
$$

## 4　合并

用第 2 节修正过的 341 式 (1)、(5) 和 $k^k/k!\le e^k$ 得
$$
 \sum_{|I|=k}|D_I(f)|\le
 \frac{\alpha^2 v}{L}\cdot 2 k^2 (C')^k D^{-(k-2)}\alpha^{k-2}.
$$
对 $D_I(f-f_J)$，同一上界将 $1/L$ 替换为 $e^{-cJ}$。常数 $C',c$ 只依赖已经在 343 中固定的参数，$c$ 可取为该篇选取 $J$ 所用的常数。先选 $D$ 使从 $k=3$ 起的系数之和至多 $\gamma_a/8$，最后才固定满足前述全部下界的 $D_*$。从 $k=2$ 起的系数之和也有界，故由 $Le^{-cJ}\le L e^{-3P}=o(1)$，(3) 中可把 $f_J$ 换回 $f$。

由 347 式 (1)，二元项之和至少 $\gamma_a t^2 L S_2$。三元及以上支撑的损失至多 $\gamma_a\alpha^2 v/(8L)=(\gamma_a/4)t^2 L S_2$。其余损失为 $o(t^2 L S_2)$。这证明了 (1)。整个论证只使用至多 $K$ 项的密度，允许原阵奇异。
