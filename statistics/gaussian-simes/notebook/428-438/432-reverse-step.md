# 432　倒序替换一次末段事件

2026-12-14。解析推导，待独立复核。本篇证明 [431 式 (1)](431-last-window.md)。保持该篇的全部记号，固定 $i\in J$。用 $C_j$ 表示与凸函数 $C$ 无关的绝对常数。

## 1　把积分位置移到一个平滑得分上

对该篇式 (3) 中的 $|y|\le P$，另外独立抽取单位指数 $E$ 和标准正态 $N$，令
$$
 r=b z(a+E)+\sigma N,\qquad
 v=z(a+W+P),\qquad \sigma^2=L/A(a).
$$
这是给定加噪投影在正尾时，原投影的条件分布。除去概率 $O(e^{-P})$ 的事件，可取 $E\le P, |N|\le P$。这时
$$
 0<r\le z(a-P)\le x_n\le v,\quad
 v-r\le C_1 L/\sqrt a,\qquad \log(v/r)\le C_1 L/a\le C_1 P^{-2}.
 \tag{1}
$$
确实 $1-b$ 在 $\sigma^2/2$ 与 $\sigma^2$ 之间，向下平移量 $(1-b)z(a)$ 与 $L/\sqrt a$ 同阶，噪声至多 $C_2 P\sqrt L/\sqrt a$，$z(a+W+P)-z(a-P)\le C_3(W+2P)/\sqrt a$，后两者均小一阶。抽样的例外部分在 (3) 中用记录和上界，代价 $O(e^{-P}/(\epsilon h))$。

## 2　保留以前的真实未过线事件和以后的凸条件

固定满足 (1) 的 $r$。若存在 $x\in[r,v]$ 满足 $Y_x\in U(u)$，而 $Y_r\notin U(u)$，由 431 式 (5)，必有
$$
 u\le Q(Y_r)< u+C_1 P^{-2}(h I_0/\eta+2M_0).
$$
$Q$ 独立于 $u$。在 $M_0\le P$ 上用 $u$ 的均匀密度，其余用 $\Pr(M_0>P)\le e/P$，得到这种例外的概率至多
$$
 C_4\left[\frac1P+\frac{P^{-2}}{\epsilon}
   \left(\frac{\mathbb E I_0}{\eta}+\frac{P}{h}\right)\right]=O(P^{-7/8}).\tag{2}
$$
这里只对一个公共高度作平均。若各个早期检验独立取不同高度，直接用并集界会带入先前的检验次数。

对中心对称开凸集 $D_0$，若某个 $Y_x\in D_0$ 但 $Y_r\notin D_0$，则沿该直线的区间截面在 $r$ 之后才开始。由 [331 第 4 节](../331-339/331-terminal-window.md)，这种例外概率至多 $(v-r)\log2/v=O(P^{-2})$。具体地，令 $q(s)=\Pr_V(\exists x\le s:Y_x\in D_0)$。由凸性与高斯边际积分，$q$ 对数凹，且 $q(0)\ge q(v)/2$。非空截面为区间，故例外概率至多 $q(v)-q(r)$。用 $\log q$ 在 $0,v$ 间的凹性得所需上界，$q(v)=0$ 时直接成立。

## 3　分母的方向

在 $Y_x\in D_0\cap\Omega,\ Y_r\in D_0$ 时，两个分母都至少是 $\epsilon h$。只须估计 $C(Y_x)$ 比 $C(Y_r)$ 大的情形。由凸性，可在实际位置 $Y_x$ 用梯度，故 [430 式 (2)](430-frozen-scores.md) 和 (1) 给出
$$
 \begin{aligned}
 C(Y_x)-C(Y_r)
 &\le (x-r)\sum_{j\in R}r_{ij}|\partial_{Z_j} C(Y_x)|\\
 &\le C_5\left(\rho L hP^{1/2}+
       \sqrt L\,e^a\sum_{j\in R:r_{ij}>\rho}w_j\right)=:d_i .
 \end{aligned}
$$
这里 $\Omega$ 仅在原位置使用，未在移动后假定同样的上界。于是
$$
 \frac1{l-C(Y_x)}
 \le\frac1{l-C(Y_r)}+\frac{d_i}{\epsilon^2 h^2}.\tag{3}
$$

## 4　合并

回到 431 式 (3)，仅看 $|y|\le P$。对其中的记录加权和，先以最大被乘值乘记录和作上界。由 431 第 4 节，去掉记录和超过 1 的部分，期望代价至多 $C_6 P^{-3/4}/(\epsilon h)$。余下在 (2) 和凸集例外上只损失 $O((P^{-7/8}+P^{-2})/(\epsilon h))$。其余位置用 (3)，于是该积分至多
$$
 \frac1{1-\eta}\mathbb E_{V,u,E,N}
 \frac{\mathbf1_{\{Y_r\in U(u)\cap D_0\}}}{l-C(Y_r)}
 +O\!\left(\frac{P^{-3/4}}{\epsilon h}+\frac{d_i}{\epsilon^2 h^2}\right).
$$
用了 $\int b_\eta(y)\,dy=1/(1-\eta)$，右侧主项已扩展到 $E,N$ 的全部取值。第 431 篇的尾误差及本篇第 1 节的误差已被吸收。主项将系数换为 1 的代价为 $O(\eta/(\epsilon h))=O(\epsilon/h)$。

对任何非负偶函数 $f$，上述抽样给
$$
 \mathbb E_{V,E,N} f(Y_r)
 =\mathbb E\left[f(Y)e^a\Pr(|b Z_i+\sigma N'|\ge z(a)\mid Y)\right],
$$
$N'$ 为独立标准正态。因为只取正尾的条件期望由偶性等于双侧尾的条件期望，前者用正态回归正好得到 $r$ 的表示。因此按 $w_i$ 累加的主项正是 431 式 (1) 右侧的期望。其余误差乘 $h$ 后至多
$$
 C_7\left[\beta\epsilon+
 \frac{\beta\rho L P^{1/2}+\sqrt L\, L_J/h}{\epsilon^2}\right]
 \le C_8(\beta\epsilon+P^4 L_J).
$$
这证明了该式。全程没有对先前真实未过线事件使用凸性。
