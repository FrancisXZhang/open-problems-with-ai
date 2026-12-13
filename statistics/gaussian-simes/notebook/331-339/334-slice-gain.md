# 334　把过线概率转成严格余量

2026-12-13。解析草稿，待独立复核。在 [333](333-window-bound.md) 中令 $W$ 为全体，$K$ 为全空间。设 $\ell=\log T,\ \gamma=\min(1,h-1)$，要求 $\gamma\ge\ell^{-1/3},\ \log h\le\ell^{1/3}$。这里单独分析该篇的 $J$，不需要 332 的平均条件。假设有固定 $\nu>0,C_0\ge1$ 满足
$$
 \max_i\frac1m\sum_{k=1}^m \exp(\nu T r_{ik})\le C_0,\qquad T=\log m . \tag{1}
$$
取固定 $0<s_0<1/4$ 足够小，使 $8s_0<\nu/2,\ C_0^{6s_0/\nu}<1+1/8$。令 $s=s_0\gamma$，由凸性有 $C_0^{6s/\nu}<1+\gamma/8$。在 333 的网格中，令 $j_*$ 为第一个满足 $t_j\ge sT$ 的下标。记 $E_j=K_j^c$，即截至第 $j$ 档已有 $M\ge h_0$，其中 $h_0=(1-4\epsilon)h$。

本篇证明对充分大 $m$ 有
$$
 J\ge c\gamma^3\Pr(E_{j_*})-O(T^{-1}) ,\quad c>0 .\tag{2}
$$
常数和误差可对上述 $h$ 与相关矩阵统一选取。下一篇给出一组条件下 $\Pr(E_{j_*})$ 的下界，它在固定水平下为正常数。

## 1　固定一个坐标后仍有未过线的概率

固定 $i$，另加独立标准正态 $N$，写 $\widetilde Z_i=b Z_i+\sigma N$。对 $t_j\le t\le2sT$，置
$$
 q_{ij}(x)=\Pr(E_j\mid\widetilde Z_i=x),\qquad x=z(t).
$$
采用高斯条件分布定义所有实数位置的函数。将证明
$$
 q_{ij}(z(t))\le1-\eta,\qquad \eta=\gamma/8.\tag{3}
$$

条件下底层向量写作 $Y_0+bxa_i$，$Y_0$ 中心高斯，协方差为 $I-b^2a_i a_i^\top$。令 $X_k=\langle a_k,Y_0\rangle$，$d_k=b^2 r_{ik}x$。第 $l\le j$ 档取 $y=z(t_l)$，则 $z(U)\le y\le x\le2\sqrt{sT}$。若 $y>2d_k$，由 $L$ 递增，
$$
 C_y(X_k+b\rho_{ik}x)
 \le \frac{G(y-d_k)}{G(y)} C_{y-d_k}(X_k)
 \le e^{6sT r_{ik}} C_{y-d_k}(X_k) .\tag{4}
$$
最后一步使用 $R(y)\le y+1/y\le3\sqrt{sT}$。为避免下标混淆，这里的 $C_y$ 使用 333 的同一个 $b$ 与 $\sigma$。

先处理 $r_{ik}>T^{-1/4}$。在 (4) 中，因 $X_k$ 方差至多 1，凸性给出最后一个因子的均值至多 $1+D_{y-d_k}\le2$，其中 $y-d_k\ge z(U)/2$。若 $y\le2d_k$，用 $L(v)\le1+|v|$ 及 $1/G(y)\le C(1+y)e^{y^2/2}$。这时 $y^2/2\le8sT r_{ik}^2$，故两种情形下该项的条件均值都至多 $C T^2 e^{8sT r_{ik}}$。由 (1)，这些下标在所有早期网格上的最大总贡献的均值至多
$$
 C(n+1)T^2 C_0 e^{-(\nu-8s)T^{3/4}}=o(1) .
$$
这里及下文总贡献含权重 $1/m$。故其超过 $\gamma/4$ 的概率为 $o(\gamma)$。

其余 $k$ 满足 $d_k\le2\sqrt{s}T^{1/4}<z(U)/2$。于是 (4) 同时适用于每个 $l\le j$。对右侧的和用以下停止比较。把 $C_v$ 中的 $L$ 换成 $\Phi$ 得 $F_v$。对 $Y_0$ 的任意中心对称开凸集 $D$，
$$
 \mathbb E[\mathbf1_D F_v(X_k)]\quad\text{随 }v\text{ 不增}.
$$
确实，$bX_k+\sigma N'$（$N'$ 独立标准正态）方差至多 1，密度与标准正态的比是偶且在正半轴不增的函数。再乘相同单调性的条件截面概率，在标准正态尾部取平均即可。又 $C_v-F_v$ 非负，且为 $|X_k|$ 的不减函数，故其均值至多 $D_v$。对 $v\ge z(U)/2$，该误差比 $T$ 的每个固定负幂都小。

各 $k$ 的 $v=y-d_k$ 随 $l$ 不减。以 (4) 右侧在小相关下标上的加权和首次达到 $1+\gamma/2$ 为停止规则。未达到的集合是中心对称开凸集，故按 333 第 2 节在这些集合上更新用 $F_v$ 算出的和，其停止积分不超过初始积分。$C_v-F_v$ 在所有档的误差合计 $o(\gamma)$，因为
$$
 \frac1m\sum_{k=1}^m e^{6sT r_{ik}}\le C_0^{6s/\nu}<1+\gamma/8 .
$$
因此过线概率至多 $(1+\gamma/8+o(\gamma))/(1+\gamma/2)$。结合大相关部分及 $h_0\ge1+3\gamma/4$，得到 (3)。

## 2　单个截面的增长

$1-q_{ij}$ 是偶对数凹函数，因为 $K_j$ 是中心对称开凸集，条件平移是线性的。以下略去下标，记
$$
 a(t)=\Pr(E_j\mid |\widetilde Z_i|\ge z(t))
 =\int_0^\infty q(z(t+v))e^{-v}\,dv .
$$
它不减，且几乎处处 $a'(t)=a(t)-q(z(t))$。取 $t_j\le t\le2sT$，写 $x=z(t),\,x'=z(t+1)$。由 $R(x')\le x'+1/x'$ 和 $x'^2\le2(t+1)$，
$$
 x'/x-1\ge1/(xR(x'))\ge1/(3T)
$$
对充分大 $m$ 成立。对数凹性、(3) 和 $q(x)\ge q(0)$ 给出
$$
 q(x')-q(x)\ge(1-q(x))
 \left[1-\exp\left\{-\frac{q(x)-q(0)}{3T}\right\}\right]
 \ge\frac{\eta}{6T}(q(x)-q(0)).
$$
若 $1-q(x')=0$，第一步仍成立。取积分中 $v\ge1$ 的部分，得
$$
 a(t)-q(x)\ge\frac{\eta}{6eT}(q(x)-q(0)).
$$
移项并用 $q(0)\le\Pr(E_j)$，得到 $a'(t)\ge c_1\gamma (a(t)-\Pr(E_j))/T$。

## 3　把相邻区间相加

令 $g_j(t)=\mathbb E[\mathbf1_{E_j} B(t)]$，这是上一节 $a(t)$ 对所有 $i$ 的平均。因此在 $[t_j,2sT]$ 上
$$
 g'_j(t)\ge c_1\gamma(g_j(t)-\Pr(E_j))/T
$$
几乎处处成立，且 $g_j$ 不减。只对截至 $j$ 的网格应用 333 式 (3)，并用 $\mathbb E B(t_j)=1$，得到
$$
 g_j(t_j)\ge h_0\Pr(E_j)-d_* .
$$
所以对 $j\ge j_*$ 且 $t_{j+1}\le2sT$，
$$
 \mathbb E[\mathbf1_{K_j}(B(t_j)-B(t_{j+1}))]
 =g_j(t_{j+1})-g_j(t_j)
 \ge\frac{c_1\gamma(t_{j+1}-t_j)}{T}
 \{(3\gamma/4)\Pr(E_{j_*})-d_*\}.
$$
这些区间总长至少 $sT-2\epsilon$，其余各段贡献非负。由 333 式 (2)，结论 (2) 成立。
