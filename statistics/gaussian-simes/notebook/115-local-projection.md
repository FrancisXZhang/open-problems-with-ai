# 115　接受事件的局部投影，给每个坐标分别选择衰减指数

2026-12-13。证明草稿。目标是处理 $m(1-\alpha)^2$ 无界的区间。这里的 p 值均为独立均匀变量，相关性将在乘回密度展开时才出现。沿用 [103](103-symmetric-hermite.md) 中归一化的概率型 Hermite 多项式 $h_n$。

## 1　结论

令 $m\ge16,\ 0<\alpha<1,\ \delta=1-\alpha,\ t=\alpha/m,\ w=t/\delta^2$。写 $A=\{U_{(l)}>lt,\ l=1,\ldots,m\}$，各 $U_i$ 独立均匀。设
$$
a_j(p)=h_{2j}(\Phi^{-1}(1-p/2)),\qquad
e(s)=\frac{1-s}{1+s},\quad 0<s<1.
$$
给定固定 $s_*<1$，有 $C=C_{s_*}$ 使得在 $w\le1/64$ 时，对任意 $1\le k\le m,\ j_i\ge1,\ 0<s_i\le s_*$ 成立
$$
\boxed{
\left|E_I\left[\mathbf1_A\prod_{i=1}^k a_{j_i}(U_i)\right]\right|
\le (Ck)^{2k}\delta\left(\frac{\alpha}{m}\right)^{k/2}
\prod_{i=1}^k s_i^{-j_i}w^{e(s_i)/2}.
}\tag{1}
$$
左侧用指定的 $k$ 个位置，未作排列求和。关键是 $s_i$ 可以各不相同。固定次数时 $s_i$ 可取小而使幂接近 $1/2$，高次数时可以增大 $s_i$，把 $s_i^{-j_i}$ 的代价交由实际相关性控制。

## 2　截断单变量

给定 $0<v\le1$，$a_{j,v}$ 在 $(0,v]$ 取原值，在 $(v,1]$ 取该段平均。它的积分为零。对 $s\le s_*$ 和 $j\ge1$，有
$$
\begin{split}
\|a_{j,v}\|_1 &\le C s^{-j}v^{1/(1+s)},\\
\|a_{j,v}\|_2+\int_0^1 |a_{j,v}(p)|p^{-1/2}dp
 &\le C s^{-j}v^{e(s)/2}.\tag{2}
\end{split}
$$
证明如下。令 $x=\Phi^{-1}(1-p/2)$。对 $N(s^{1/2}x,1-s)$ 相对于标准正态的密度比，按高斯生成函数计算其在 $h_{2j}$ 上的内积，恰为 $s^j h_{2j}(x)$。将该比的平方对标准正态积分并配方，得到
$$
s^{2j}|h_{2j}(x)|^2
\le (1-s^2)^{-1/2}\exp\left(\frac{s x^2}{1+s}\right).
$$
因 $x^2\le2\log(1/p)$，有 $|a_j(p)|\le C s^{-j}p^{-s/(1+s)}$。直接在 $[0,v]$ 上积分即可。若 $v\le1/2$，常值部分至多 $2\int_0^v |a_j|$。若 $v>1/2$，该段函数从一开始就由 $C s^{-j}$ 控制。$s_*$ 严格小于 1 保证积分常数一致。

## 3　小水平的直接计算

设 $\alpha\le1/2$。由均值为零，只须估计拒绝事件。按首次越线排名 $l$ 分割，记 $v=lt$，$N(v)=\#\{i:U_i\le v\}$。判定这档只需记录所有不超过 $v$ 的值和标签。条件期望把积中每个因子改为 $a_{j_i,v}$。该档上 $N(v)\ge l$，乘以 $2^{N(v)-l}$ 再去掉档的限制，按绝对值和独立性上界为
$$
2^{k-l}(1+v)^{m-k}\prod_{i=1}^k\|a_{j_i,v}\|_1
\le C^k e^{-(\log2-1/2)l}(lt)^{k/2+E}\prod_i s_i^{-j_i},
\quad E=\tfrac12\sum_i e(s_i).
$$
因为 $k/2+E\le k$，求和只多付出 $(Ck)^k$，将一半指数用于控制 $l^k$ 的最大值即可。由 $t\le w,\ \delta\ge1/2$ 得 (1)。

## 4　在首段通过、后段有越线时提取系数

以下 $\alpha\ge1/2$，故 $m\delta^2\ge32$。置 $K_0=\lceil\delta^{-2}\rceil,\ u_0=K_0t\le2w$。$A_0$ 只检查前 $K_0$ 个排名。若 $K_0\le K<m$，记 $u=Kt$，$A_u$ 只检查前 $K$ 个排名，$B_u$ 表示某个 $l>K$ 有 $N(lt)\ge l$。有 $A=A_u\setminus B_u$。

固定 $u_0\le v\le1$，令
$$
F(p)=1+m^{-1/2}g(p),\qquad
g(p)=\sum_{i=1}^k z_i a_{j_i,v}(p),\qquad
|z_i|=\frac{\gamma}{k}s_i^{j_i}v^{-e(s_i)/2}.
$$
此处 $z_i$ 为不同的复变量，即使 $j_i$ 重复也分开。取 $\gamma>0$ 仅依赖 $s_*$ 且充分小，由 (2)，
$$
\int g=0,\qquad
\|g\|_2+\int_0^1 |g(p)|p^{-1/2}dp\le1/16.
$$
取 $f=|F|,\ L=\int f,\ H(x)=L^{-1}\int_0^x f$。则 $1\le L\le(1+\|g\|_2^2/m)^{1/2}$，$L^m\le e$。以 $P_H$ 表示每点独立、分布函数均为 $H$ 的概率。我们证明
$$
P_H(A_0)\le C\delta,\qquad P_H(B_u)\le C e^{-c\delta^2 K} .\tag{3}
$$

第一式用 [108 第 1、3 节](108-poisson-ballot.md) 的左端计数估计。将 $mf$ 作泊松强度，前 $K_0$ 段之后还有均值至少 $m/2$ 的独立泊松计数，因为 $\int_{u_0}^1 f\ge1-u_0-\|g\|_2/\sqrt m$。给定前段，补到总数为 $m$ 的概率至多 $C/\sqrt m$。还原到 $m$ 个独立点时，乘数 $m!e^{mL}/(mL)^m$ 至多 $C\sqrt m$，由 $1\le L\le1+1/m$。把每段均值降至不超过 1，以初值 1 放宽左端条件，108 式 (1) 中的漂移之和至多
$$
2\delta\sqrt{K_0}+\sqrt m\int_0^{u_0}|f-1|p^{-1/2}dp\le C.
$$
故概率至多 $C/\sqrt{K_0}\le C\delta$。

第二式中，$l\ge K$ 时
$$
mH(lt)\le \alpha l+\|g\|_2\sqrt{\alpha l}
\le(1-\delta/2)l,\qquad
mH(Kt)\ge c K
$$
因为 $\delta\sqrt K\ge1$，后一式由 $m L H(Kt)\ge\alpha K-\|g\|_2\sqrt{\alpha K}$ 得到。随 $l=m,\ldots,K$ 递减，$N(lt)/H(lt)$ 是反向观察的鞅，见 [104 第 4 节](104-ballot-projection.md) 的条件均匀论证，改用分布 $H$ 下的区间质量比即可。若 $B_u$ 发生，该鞅乘 $H(u)$ 后的最大值至少 $mH(u)/(1-\delta/2)$。对参数 $\theta=\delta/4$ 的指数次鞅用最大值界，得到
$$
P_H(B_u)\le
\exp\left(mH(u)\{e^\theta-1-\theta/(1-\delta/2)\}\right)
\le e^{-c K\delta^2}.
$$
最后用 $e^\theta\le1+\theta+\theta^2$。

在独立乘积测度下，$A_u$ 随各 p 值增加而不减，$B_u$ 不增，故 $P_H(A_u\cap B_u)\le P_H(A_0)P_H(B_u)$。一维可对独立副本作两函数差的乘积并取均值，高维逐个条件化归纳即可。因此对 $D=A$ 或 $D=A_u\cap B_u$，
$$
\left|\int_D\prod_{l=1}^m F(p_l)d\boldsymbol p\right|
\le L^m P_H(D)\le C\delta
\begin{cases}
1,&D=A,\\
e^{-c K\delta^2},&D=A_u\cap B_u .
\end{cases}\tag{4}
$$
将 $F$ 先取模再归一化是必要的，复多项式本身没有概率解释。

## 5　排列对称消去位置数

事件 $D$ 对标签对称。令 $P_v=\prod_{i=1}^k a_{j_i,v}(U_i)$。取 (4) 左侧积分中 $z_1\cdots z_k$ 的系数，恰是
$$
(m)_k m^{-k/2} E_I[\mathbf1_D P_v],\qquad (m)_k=m!/(m-k)!.
$$
由 Cauchy 系数界和 $(m)_k\ge(m/e)^k$，可把 (4) 的右侧乘
$(C k)^k m^{-k/2} v^E\prod_i s_i^{-j_i}$ 控制 $|E_I[\mathbf1_D P_v]|$。

从 $K_0$ 起按倍增列出 $K<m$，再在所有 $Kt$ 后补 1。相邻 $u<v$ 有 $v\le4u$。按 104 的条件期望恒等式，
$$
E_I[\mathbf1_A P_1]=E_I[\mathbf1_A P_{u_0}]
-\sum_{u<v\ {\rm 相邻}} E_I[\mathbf1_{A_u\cap B_u}(P_v-P_u)].
$$
因为 $P_u=E[P_v\mid\mathcal F_u]$，$\mathcal F_u$ 只保留所有不大于 $u$ 的值及标签。上式中 $u_0^E\le(2w)^E$，且
$$
\sum_{\rm 层}v^E e^{-cK\delta^2}
\le(4w)^E\sum_{\rm 层}(K\delta^2)^E e^{-cK\delta^2}
\le(Ck)^k w^E.
$$
最后 $m^{-k/2}\le2^{k/2}t^{k/2}$。合并得到 (1)，包括 $k$ 随 $m$ 增长的情况。
