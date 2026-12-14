# 404　可能的反例必须满足的首次越界分布

2026-12-14。局部解析证明草稿，待独立复核。接 [400](400-early-counts.md) 和 [403](403-prefix-equivalence.md)。这里所有计数和越界概率都在全局零假设下。结论以拒绝概率逼近上限为前提。

## 1　结论

令 $m\to\infty,\ T=\log m$，要求 [399 式 (1)](399-subset-gain.md) 的 $\log M=o(T)$。沿所给序列设 $h_m=1/\alpha_m\to h\in(1,\infty)$，且 $h_m F_R(\alpha_m)\to1$。取任意实数尺度 $S=S_m\to\infty$，$S\le T$。定义
$$
 H_t=\frac{e^t}m\#\{i:p_i\le e^{-t}\},\qquad
 \tau_m=\inf\{t\ge0:H_t\ge h_m\},
$$
空集的下确界为无穷。可以抽出子列，并取一个非增函数 $b:(0,1)\to[0,1]$，使在其每个连续点 $x$ 有
$$
 \boxed{\quad
 H_{xS}\longrightarrow b(x)\quad\text{依概率},\qquad
 \Pr(\tau_m\le xS)\longrightarrow\frac{1-b(x)}{h-b(x)} .
 \quad}\tag{1}
$$
并且 $b(x)$ 由 $\mathbb E\min(H_{xS},1)$ 的子列极限确定。若只给定一个固定时刻的计数收敛，通常推不出首次越界概率。这里利用了整体拒绝概率的假设。

## 2　用较晚的截断均值给较早的计数作下界

固定 [399](399-subset-gain.md) 的参数，取其中计算 $d$ 所用的 $s=S$。考虑两种量 $X_t$，可为 $H_t$ 或 $B_t$，各自是 $\sum_i w_i f_{i,t}(Z_i)$，其中 $f_{i,t}$ 非负、均值为 1。若 $t/S\to y\in(0,1)$，任意 $0<y'<y$，有
$$
 \mathbb E[f_{i,t}(Z_i)\mathbf1_{\{|Z_i|<z(y'S)\}}]=o(1)
 \tag{2}
$$
对所有行一致。原始计数此项为零。平滑计数用 400 第 4 节的条件比较，$b_t\to1$，在 $\nu$ 概率趋于 1 的一批参数上，$u(t,v)\ge(y+y')S/2$。给定新增噪声的投影超过相应门槛，原投影绝对值低于 $z(y'S)$ 的概率趋零。

给定 $0<x<y'<y$，用 $s=y'S$，在 [398 式 (1)](398-retained-labels.md) 中取
$$
 f_i=f_{i,t}\mathbf1_{\{|Z_i|\ge z(s)\}},\qquad
 d_i=f_i/\max(1,X_t) .
$$
故 $K=1$ 且 $\beta=\mathbb E\min(X_t,1)+o(1)$。对任意 $r/S\to x$，由第 400 篇的原始计数结论，
$$
 \mathbb E|H_r^\lambda-\beta|\to0,\qquad
 \mathbb E|B_r^\lambda-\beta|\to0 .
$$
后式对本篇给定的平滑参数成立，因为 $u(r,v)\le r$，且 $P_{b_r}$ 保常数并在高斯 $L^1$ 上收缩。应用第 400 篇得到第一式时所用的辅助网格和本篇可以不同，结论只涉及 $H$。于是若 $Y_r$ 取为 $H_r$ 或 $B_r$ 中任一种，由 $Y_r\ge Y_r^\lambda$
$$
 \mathbb E\left(\mathbb E\min(X_t,1)-Y_r\right)_+\to0,\qquad
 \mathbb E\min(Y_r,1)\ge\mathbb E\min(X_t,1)-o(1).
 \tag{3}
$$
该比较不假定两个时刻的计数独立。

## 3　取极限

对所有有理数 $q\in(0,1)$，用对角子列使 $\mathbb E\min(H_{qS},1)$ 有极限。由 (3) 它在有理数上非增，通过右极限取一个非增的右连续版本 $b$。对 $r/S\to x$ 且 $x$ 为连续点，用两个有理数从左右夹逼，两次用 (3) 得
$$
 \mathbb E\min(Y_r,1)\to b(x),\qquad
 \mathbb E(b(x)-Y_r)_+\to0 .
$$
因而 $\min(Y_r,1)\to b(x)$ 在 $L^1$ 中成立。若 $b(x)<1$，则 $Y_r\to b(x)$ 依概率。若 $b(x)=1$，用 $\mathbb E Y_r=1$，甚至得到 $\mathbb E|Y_r-1|\to0$。当 $b(x)<1$ 时，未宣称原始计数有同样的平均绝对误差收敛。

## 4　首次越界

在第 403 篇的网格上，取任意 $t_j/S\to x$。由上一节，$B_{t_j}\to b(x)$ 依概率。在 $D_j$ 上 $0\le B_{t_j}\le C_{t_j}<l\le h_m$，因此
$$
 \mathbb E[\mathbf1_{D_j} B_{t_j}]=b(x)\Pr(D_j)+o(1) .
$$
代入 403 式 (3) 得 $h_m\Pr(E_j)+b(x)(1-\Pr(E_j))=1+o(1)$。由于 $h-b(x)>0$，可解出所需极限。由 403 式 (1)，原始前缀事件有同样的概率极限。$V/S$ 的下极限至少为 1，故可分别取紧挨 $xS$ 左右的网格点夹住 $\Pr(\tau_m\le xS)$。这就证明 (1)。

例如 $b(x)=1$ 意味着在 $xS$ 前越界的概率趋零。若 $b(x)=0$，则在该时刻以前已经实现渐近的全部拒绝概率。对跳跃点和最后的 $x=1$，此处没有给出公式。

## 5　连续点上的确定性分组

还有一种解释。给定这样的 $x$，用确定的边际积分分组
$$
 q_i(x)=\mathbb E\left[
 \frac{e^{xS}\mathbf1_{\{|Z_i|\ge z(xS)\}}}{\max(1,H_{xS})}\right],
 \qquad I_x=\{i:q_i(x)\ge1/2\}.
$$
令 $H_t^I$ 只取集合 $I$ 中的项，保留原权重，$B_t^I,C_t^I$ 同理。沿同一子列，
$$
 \begin{aligned}
 |I_x|/m&\to b(x),\qquad
 \frac1m\sum_i|q_i(x)-\mathbf1_{\{i\in I_x\}}|\to0,\\
 \sup_{0\le t\le xS}H_t^{I_x}&\to b(x)\quad\text{依概率},\qquad
 \sup_{t\ge xS} H_t^{I_x^c}\to0\quad\text{依概率}.
 \end{aligned}\tag{4}
$$
所以两部分在不同时间段的贡献可以分开控制。该分组只使用分布，不使用待检验的样本。

**权重趋向两个端点。** 固定 $0<\varepsilon<1/2$，令 $J_\varepsilon=\{i:q_i(x)\ge\varepsilon\}$。在 $s=xS$ 时，取 398 第 1 节的 $f_i=e^s\mathbf1_{\{|Z_i|\ge z(s)\}}$，对 $i\in J_\varepsilon$ 取
$d_i=f_i\varepsilon/(q_i(x)\max(1,H_s))$，其余置零。得到可保留权重 $\lambda_i=\varepsilon w_i\mathbf1_{\{i\in J_\varepsilon\}}$。故对任意连续点 $y<x$，有 $H_{yS}^{J_\varepsilon}-|J_\varepsilon|/m\to0$ 在 $L^1$ 中成立。由全体 $H_{yS}$ 的概率极限，$\limsup |J_\varepsilon|/m\le b(y)$，让 $y\uparrow x$ 得上界 $b(x)$。又 $\sum_i w_i q_i(x)\to b(x)$。所以
$$
 \limsup\sum_{i\in J_\varepsilon}w_i(1-q_i(x))\le\varepsilon .
$$
由 $I_x\subset J_\varepsilon$，且在 $J_\varepsilon\setminus I_x$ 上 $q_i(x)\le1-q_i(x)$，得到 (4) 第一行。

**两批分开。** 对连续点 $y>x$，用 $I_y$ 及相应的 $\varepsilon=1/2$ 版本，取 $s=yS$，由 400 式 (2) 得
$$
 H_{xS}^{I_y}\to b(y)\text{ 在 }L^1\text{ 中},\qquad
 \sup_{t\le xS}H_t^{I_y}\to b(y)\text{ 依概率}.
$$
因 $1-1/\max(1,H_{xS})$ 有界且依概率趋零，将其乘 $H_{xS}^{I_y}$ 后期望趋零。这表明 $\sum_{i\in I_y}w_i(1-q_i(x))\to0$，故 $|I_y\setminus I_x|/m\to0$。现在 $|I_x\setminus I_y|/m\to b(x)-b(y)$，对差集使用 [306 式 (4)](../305-309/306-smoothed-maximal.md) 的全程上界，再让连续点 $y\downarrow x$。结合 $t=0$ 时的确定下界得 (4) 中前段的结论。

取 $v=xS-1$。对 $I_y$ 使用第 2 节的平滑比较，有 $B_v^{I_y}\to b(y)$ 在 $L^1$ 中成立。由于 $|I_y\setminus I_x|/m\to0$，以及 $B_v\to b(x)$ 依概率，让 $y\downarrow x$ 可知 $B_v^{I_x^c}\to0$ 依概率。由延长误差的期望至多 $d^4$，也有 $C_v^{I_x^c}\to0$ 依概率。固定 $a>0$，用凸集 $D=\{C_v^{I_x^c}<a\}$，则 $\Pr(D^c)\to0$，且由 [393 式 (2)](../390-397/393-moving-noise.md)
$$
 \mathbb E[\mathbf1_D H_v^{I_x^c}]\le\mathbb E[\mathbf1_D B_v^{I_x^c}]\le a.
$$
对各固定 $u>0$，用 [380 式 (1)](../377-382/380-quadratic-tail.md) 的斜坡比较，
$$
 \Pr\big(\sup_{t\ge xS}H_t^{I_x^c}\ge u\big)
 \le\Pr(D^c)+ea/u .
$$
最后令 $a\downarrow0$，得 (4) 的末段结论。

## 6　分出一个同样逼近上限的子问题

若 $0<b(x)<1$，令 $m'=|I_x^c|$，$\gamma_m=m'/m\to1-b(x)$。存在 $h_m'\to(h-b(x))/(1-b(x))$，使这一批单独用等权 $1/m'$ 后也有
$$
 h_m' F_{R[I_x^c]}(1/h_m')\longrightarrow1 .
$$
确实，由 (4) 可取确定的 $\varepsilon_m\downarrow0$ 使前段 $H_t^{I_x}\le b(x)+\varepsilon_m$ 同时成立的概率趋于 1。令 $h_m'=(h_m-b(x)-\varepsilon_m)/\gamma_m$，最终大于 1。由 (1) 中的首次越界概率，所选子系统的拒绝概率下极限至少为 $(1-b(x))/(h-b(x))$。又其第 399 篇的指数平均至多为 $M/\gamma_m^2$，因为 $m'\le m$，故第 394 篇给出匹配的上极限。此处只传递了逼近等号的性质，未推断子系统自身违反不等式。
