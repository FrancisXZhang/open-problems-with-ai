# 424　合并前段与极小 p 值

2026-12-14。解析推导，待独立复核。条件见 [417](417-near-partners.md)，输入和事件见 [419](419-prefix-rotation.md)。给定 $Y$ 后，令 $\Psi$ 为 [422](422-local-ratios.md) 的泊松模型在全部排名中的越界概率。它依赖 $m,K,Y,\alpha$。记 $o_*(1)$ 为先令 $m\to\infty$ 再令 $K\to\infty$ 的误差。

## 1　条件极限公式

有
$$
 F_R(\alpha)=\Pr(E)+\mathbb E[\mathbf1_D\Psi]+o_*(1).\tag{1}
$$
由 [420 式 (2)](420-terminal-intensity.md)，可先只看前 $n$ 个最小 p 值的排名。对每个固定 $n$，用 422 第 3 节和端点 $k\alpha$，$1\le k\le n$，得
$$
 \Pr(D\cap A_n)=\mathbb E[\mathbf1_D\Psi_n]+o_*(1).
$$
$\Psi_n$ 只用泊松模型的前 $n$ 个排名。取小的固定 $\delta>0$，由 420 第 1 节和 422 式 (5) 得
$$
 \Pr(D,\Lambda>h-\delta)\le C\delta+o_*(1).
$$
其余区域用 [423 式 (3)](423-ray-payment.md)，得
$$
 0\le\mathbb E[\mathbf1_D(\Psi-\Psi_n)]
 \le C\delta+C_{\delta,h_+}\mathbb E B/n+o_*(1).
$$
$\limsup_m\mathbb E B$ 一致有界。在两个系统参数的上极限之后令 $n\to\infty$，最后令 $\delta\downarrow0$，得 (1)。

## 2　两部分余量

记
$$
 \Gamma_m=1-h\Pr(E)-\mathbb E[\mathbf1_D H_V(Y)].
$$
由 (1)、
$\mathbb E|\Lambda-H_V(Y)|\le\mathbb E|\Lambda-\Lambda^0|+\mathbb E|\Lambda^0-H_V(Y)|=o_*(1)$，有
$$
 \boxed{\quad
 1-hF_R(\alpha)=\Gamma_m+\mathbb E[\mathbf1_D(\Lambda-h\Psi)]+o_*(1).
 \quad}\tag{2}
$$
其中 $\Gamma_m\ge-o(1)$ 由 419 式 (3) 得到，$\Lambda-h\Psi\ge0$ 由 423 式 (1) 得到。第二项采用整批的比例，未把小 p 值直接换成单个独立点。两个非负主项若都消失，(2) 对剩余误差的正负没有判断。

还有一个只用原始计数的表达式。令 $A=\{P(Y)\ge h\}$，则
$$
 \Gamma_m=\mathbb E[\mathbf1_A(H_V(Y)-h)]+o(1).\tag{3}
$$
这是因为 $\mathbb EH_V(Y)=1$，$A$ 与 $E$ 对称差概率趋零，且 $H_V(Y)$ 的二阶矩由 420 式 (1) 控制。式 (3) 没有断言 $H_V(Y)$ 在每个已过线样本上都高于 $h$。
