# 181　平面上单条参考线的下尾条件正依赖判据

2026-12-13，证明草稿。与 [179](179-planar-regression.md)、[180](180-arc-order.md) 合读。这里去掉 180 中的逐项 $s_j\le1/2$。尚未独立核查，不判断首创性。

## 1　精确判据

取一个至多秩二的标准高斯向量，固定参考项 $i$。合并所有相同无向投影直线，记其它直线各有一个代表 $j$。记 $p_j=2\Phi(-|Z_j|)$。则以下两条等价。
$$
\begin{array}{ll}
\text{(i)} & \text{对每个 p 值的递增 Borel 事件 }D,\quad
t\longmapsto P(D\mid p_i\le t)\text{ 在 }(0,1]\text{ 上不减},\\[2mm]
\text{(ii)} & \displaystyle \sum_{j\ne i}\sqrt{1-\rho_{ij}^2}\le1 .
\end{array} \tag{1}
$$
条件 (i) 是下尾条件形式。只判定对一条参考线的要求。若要对所有参考项成立，则对每个不同方向分别检查 (ii) 即可。在这种情形下对所有检验水平和权重都有 Simes 不等式，由 180 第 5 节直接得到。

必要性由 179。充分性中无其余直线时显然，若某项 $s_j=\sqrt{1-\rho_{ij}^2}=1$，则它是唯一其余方向，与参考项独立，直接成立。以下假定 $0<s_j<1$。使用 180 第 1、2 节的归约，只须证明其中每个分支的角长度界。

## 2　角度记号和一个单侧界

沿用 $x=\cos\theta,\ y=\sin\theta,\ v=\cos\beta,\ b=\sin\beta$，$0<\beta<\pi/2$，$-\beta<\theta<\beta$，$h_j=-c_j/s_j,\ A_j=v h_j$。为免符号混淆另记
$$
d_j=\sqrt{1-s_j^2}=s_j |h_j|,\qquad
\omega_j=\arcsin s_j,\qquad \psi_j=\arccos s_j .
$$
对开区间 $I=(l,r)$ 考察
$$
l<L=\max_j(A_j-|y-h_jx|)\le
U=\min_j(A_j+|y-h_jx|)<r .
$$
总有 $L\le vy/x\le U$。目标长度是 $y\in I$ 的角长度。以下先只看 $0<r<b$ 和 $U<r$，令 $t=\arcsin r<\beta$。这要求某一项满足
$$
A_j<r,\qquad |y-h_j x|<r-A_j. \tag{2}
$$

正斜率项只有 $0<A_j<r$ 时才参与，每项的角长度至多
$$
2\arcsin(s_j r-d_j v)\le 2s_j t-2d_j v. \tag{3}
$$
因为 $y-h_j x$ 在左端值为 $-b-A_j<-(r-A_j)$，若起初下降则仍在区间外，随后只在上升段经过目标区间。该段取反正弦主支，得到第一式。第二式用 $\arcsin(s_j r)\le s_j t$，反正弦的导数至少为 1。这一上界允许经过 $y<0$ 的部分。

若有负斜率，令 $s$ 是其中最大的 $s_j$，$d=\sqrt{1-s^2}$，$\omega=\arcsin s,\ \psi=\arccos s$。所有负斜率的 (2) 都要求
$$
y+(d/s)(x-v)<r,
\qquad \cos(\theta-\omega)<d v+s r .
$$
第一步用 $x-v>0$ 且 $d/s$ 是其中最小的绝对斜率。因为 $d v+s r<d v+s b=\cos(\beta-\omega)$ 且 $\theta-\omega\in(-\pi,\pi)$，只能有
$$
\theta<\omega-\arccos(d v+s r)=\arcsin(d v+s r)-\psi
\le 2\omega-\beta . \tag{4}
$$
因此负斜率部分总在左端一段至多 $2\omega$ 的角内，若没有则以 $s=\omega=0$ 表示长度为零。

## 3　分支左端低于 $-b$

与 180 第 4 节相同，靠反射、整弧覆盖以及 $vy/x\in I$，只须看 $l<-b$ 且 $0<r<b$。要证 (2) 的并角长度至多 $\beta+t$。若没有正斜率参与，则 $U<r$ 蕴含 $y<r$，直接成立。否则分两种情形。

**有一条参与的正斜率满足 $p=s_j>1/2$。** 记 $d_+=\sqrt{1-p^2}$。由 (3)、(4) 以及总和条件，上界为
$$
2(1-s)t-2d_+ v+2\arcsin s .
$$
由于 $s\le1-p<1/2$，有
$$
\beta+t-2(1-s)t\ge2s\beta,\qquad
s\beta+d_+\cos\beta\ge\arcsin s . \tag{5}
$$
第二式的左侧关于 $\beta$ 凹，在 0 和 $\pi/2$ 验证即可。确有 $d_+\ge\sqrt{s}\ge(\pi/3)s\ge\arcsin s$，以及 $(\pi/2)s\ge\arcsin s$。所以角长度不超过目标。

**所有参与的正斜率都满足 $s_j\le1/2$。** 若没有负斜率，用 (3) 直接得 $2t\le\beta+t$。否则，由任一个参与的正斜率有 $v<s_j$，因为 $v h_j<r<b=\sqrt{1-v^2}$。所以 $v\le\min(1/2,1-s)$，且至少一个参与的 $d_j\ge\sqrt3/2$。需要的估计为
$$
\arcsin(s r+d v)\le s t+1.6v . \tag{6}
$$
为证该式，令 $f(z)=\arcsin(s r+d z)$，$0\le z\le v$。有 $f(0)\le s t$，$f'(0)\le1$。又
$$
\sqrt{1-(s r+d v)^2}\ge |d b-s v|,
\qquad
b-\frac{s v}{d}\ge\frac{\sqrt3}{2}-\frac{2}{3\sqrt3} >\frac1{2.2}.
$$
最后用 $sv/d\le s\sqrt{1-s}$ 及其在 $[0,1]$ 的最大值。故 $f'(v)<2.2$。导数 $f'$ 凸，积分上界为两端平均乘以 $v$，这就得到 (6)。

由 (4)，负斜率给出的长度至多 $\beta+\arcsin(sr+dv)-\psi$。此上界非负，因为 $\arcsin(sr+dv)\ge\arcsin(dv)\ge\psi-\beta$，最后一步由 $\sin(\psi-\beta)=dv-sb$ 得到。再加 (3)，总长至多
$$
\beta+s t+1.6v-\psi+2(1-s)t-\sqrt3 v\le \beta+t .
$$
末步用 $\psi=\arccos s\ge(\pi/2)(1-s)\ge(1-s)t$。至此处理了有端点超出 $[-b,b]$ 的全部情况。

## 4　分支两端都在 $[-b,b]$ 中

令 $-b\le l<r\le b$，$J=\{j:l<A_j<r\}$。若 $J$ 为空，直接用 180 式 (6) 后的论证，那里不需要 $s_j\le1/2$。否则由 180 式 (5) 及其后的递增段比较，角长度至多
$$
\sum_{j\in J}\left\{\arcsin(s_j(r-A_j))+\arcsin(s_j(A_j-l))\right\}. \tag{7}
$$
为明确适用范围，这一步只需要 $s_j>0$。将 $A_j+\sin\theta-h_j\cos\theta$ 在两端的值 $-b,b$ 与 $l,r$ 比较即可，反正弦的两个参数都在 $[0,1]$ 内。

若 $0\le l<r$，(7) 各参数之和至多 $r-l\le1$，故 (7) 至多 $\arcsin(r-l)\le\arcsin r-\arcsin l$。这里用 $\arcsin$ 在非负半轴上的超可加性。$l<r\le0$ 可反射。下面设 $l=-m<0<r$，记 $M=\max(m,r)$。

**只要 (7) 的每个参数都不超过 $M$，结论就成立。** 因为所有参数之和至多 $m+r$，而反正弦在 $[0,M]$ 上递增且凸。把两个均在内部的参数中较小者向较大者转移，直到一个达到 0 或 $M$，总值不减。反复操作得上界 $\arcsin m+\arcsin r$。

对 $s_j\le1/2$ 的项，参数当然不超过 $M$。若 $p=s_j>1/2$ 且 $J$ 中另有一个 $k$，则 $s_k\le1-p$，$d_j\le d_k$，由 $|A_k|\le M$ 得
$$
d_j v\le d_k v=s_k |A_k|\le(1-p)M .
$$
故 $j$ 的每个参数至多 $p M+d_j v\le M$。这也处理了任意多个内部中心。

## 5　唯一内部中心，且对应 $p=s_j>1/2$

反射后可设 $A_j>0$。记 $d_+=\sqrt{1-p^2}$，$\psi_+=\arccos p$，$t=\arcsin r,\ u=\arcsin m$。

若 $m\le r$，则 $v\le\cos t$。由 $v h_j<r\le b$ 有 $v<p$，但 $t$ 未必超过 $\psi_+$。为避免对端点符号的假设，先将 (7) 写成
$$
f(z)=\arcsin(pr-z)+\arcsin(pm+z),\qquad z=d_+v .
$$
在 $[0,\min(pr,d_+\cos t)]$ 上两参数非负，且第二个至多 $p\sin u+d_+\cos u\le1$。$f$ 凸，$f(0)\le t+u$。若右端为 $d_+\cos t$，则第一项等于 $t-\psi_+$，第二项不超过 $u+\psi_+$，得到所需界。若右端为 $pr\le d_+\cos t$，则 $t\le\psi_+$ 且 $p\le\cos t$。这时
$$
p(m+r)\le\cos t\,(\sin u+\sin t)\le\sin(u+t).
$$
因 $0\le u+t<\pi$，反正弦不超过 $u+t$。两端均已验证，故实际参数也成立。

若 $m>r$，直接用第 2 节。因为 $A_j$ 是唯一内部中心，$L>l$ 必由 $A_k\ge A_j>0$ 的某项达到，因而 $y>l$，即 $\theta>-u$。在 $U<r$ 中，唯一可参与的正斜率项就是 $j$。因此总角长度至多
$$
2\arcsin(pr-d_+v)+\max(0,u-\beta+2\arcsin s).
$$
若最大值为零，这不超过 $2t\le u+t$。否则用 (3)、(5)，并用 $p\le1-s$，
$$
2\arcsin(pr-d_+v)+2\arcsin s\le\beta+t.
$$
仍得 $u+t$。这里 $r<b$ 自动成立。由此完成所有区间的角长度比较。按 180 第 2 节求和积分，证得 (1)。

## 6　对一般问题的限制

本判据只讨论同一平面中的投影。即使在平面上，若任一参考线的和超过 1，(1) 也只是说明不能对该线使用下尾条件单调性。没有给出 Simes 反例。[179](179-planar-regression.md) 和 [178](178-explicit-cone.md) 的例子说明这种失败完全可以与所有水平的 Simes 控制并存。这里也没有证明给定 $p_i=t$ 的逐点条件单调性。

## 7　程序交叉检查

[check_planar_order.py](../checks/check_planar_order.py) 直接取 $L=l$、$U=r$ 可能出现的所有直线和单位圆的交点，并在每段中点判断事件。它没有使用本篇给出的角长度上界公式。[记录](../results/planar-order-checks.txt) 覆盖 79 组斜率、2,607 个半径截面和 369,841 个区间。设定的浮点超差门槛为 $10^{-11}$，没有触发。此检查不能排除离散网格外的失败，也不认证浮点误差。
