# 1173　按绝对值筛选后，独立变量线性组合的凸函数均值

2026-12-15。解析证明草稿，待独立复核。通过一个确定的截点将随机门槛消去。配合 [1172](1172-shift-curvature.md) 得到可用于插入导数的比较。

## 1　筛选引理

令 $X_1,\ldots,X_n,W$ 相互独立，实随机变量 $X_j$ 均关于零对称。令
$$
        Y=\sum_j c_j X_j+\sigma W,\qquad U=(|X_1|,\ldots,|X_n|).
$$
取任意非负可测函数 $b(U)$，对每个坐标不增，允许取无穷。记 $A=\{|Y|<b(U)\}$。对于 $[0,\infty)$ 上任意有限、不减、凸函数 $\psi$，若 $\mathbb E|\psi(|Y|)|<\infty$，则
$$
     \boxed{\qquad
       \mathbb E[\psi(|Y|)\mathbf1_A]\le\mathbb E[\psi(|Y|)]\Pr(A).
            \qquad}                                                   \tag{1}
$$
可以进一步要求 $U$ 落在任意逐坐标向下封闭的可测集合中，只需将该集合之外的 $b$ 置零。这里对 $W$ 的分布没有对称要求。

证明。记 $\mu=\mathbb E\psi(|Y|)$。若 $\psi$ 为常数或 $\mu=\psi(0)$，直接成立。否则可取 $s>0$ 使 $\psi(s)=\mu$，因为非恒定的不减凸函数无上界，在正半轴内部连续，在零点由单调性和连接零点的弦得到右连续。置 $L=\psi(|Y|)-\mu$，则逐点有
$$
                      L\mathbf1_A\le L\mathbf1_{\{b(U)\ge s\}}.       \tag{2}
$$
当 $b<s$ 时左边非正。当 $b\ge s$ 时，舍去的 $|Y|\ge b$ 部分非负。

给定 $U$ 用独立对称符号恢复 $X_j$，零值处符号无关。由凸性，
$$
       t\longmapsto\frac12\{\psi(|v+c_j t|)+\psi(|v-c_j t|)\}
$$
对 $t\ge0$ 不减，因它是实轴上的偶凸函数。固定其余项并取平均，得 $\mathbb E[L\mid U]$ 逐坐标不减。右端指示量逐坐标不增。独立坐标上的这两个函数协方差非正，可用一维独立副本之差乘积并对坐标逐个条件化证明。于是 (2) 右端期望至多为 $\mathbb E L\Pr(b\ge s)=0$。这证明了 (1)。

特别地，若 $Y$ 为标准正态，取 $\psi(t)=t^2$ 即得
$$
             \mathbb E[Y^2\mathbf1_A]\le\Pr(A).                       \tag{3}
$$
此时 (2) 使用的截点恰为 1。直接核查也可以，条件二阶矩为 $\sum_j c_j^2 U_j^2+\sigma^2\mathbb E W^2$，逐坐标不减（$\sigma=0$ 时省略末项）。结论 (1) 限于所给函数类，尚未证明筛选后的所有尾概率都不增。

## 2　对数缩放

现在令输入均为独立标准正态，$\sum_j c_j^2+\sigma^2=1,\ \sigma>0$。对任意上述 $b$，置
$$
        H(t)=\Pr(|Y|<e^t b(U)),\qquad
        K=\frac12+\frac{2}{5\sigma^2}.
$$
则在整条实轴
$$
                       H''(t)+K H(t)\ge0.                             \tag{4}
$$
给定所有 $X_j$，取 [1172 式 (1)](1172-shift-curvature.md) 中的均值和半宽分别为
$$
        m=\sum_j c_j X_j/\sigma,\qquad a=e^t b(U)/\sigma .
$$
对数半宽导数等于对 $t$ 的导数。若 $b=0$，条件概率恒为零。若 $b=\infty$，条件概率恒为 1，两种情形也满足所需弱式。交换两次微分与期望合法。事实上对有限正半宽，导数是 $a\phi(a\pm m)$、$a^2(a\pm m)\phi(a\pm m)$ 等项的有限和。由 $a\le|a\pm m|+|m|$，绝对值均受 $C(1+m^2)$ 控制。取平均得到
$$
 H''(t)+\tfrac12 H(t)+
     \frac{2}{5\sigma^2}\mathbb E[Y^2\mathbf1_{\{|Y|<e^t b(U)\}}]\ge0 .
$$
由 (3) 得 (4)。在使用第 1 节时筛选函数是 $e^t b$，其单调性不变。

## 3　同时向两个方向缩放

令 $L(t)=[H(t)+H(-t)]/2$，于是 $L'(0)=0$，$L''+K L\ge0$。在 $0\le t\le\pi/\sqrt K$ 内，
$$
 \begin{aligned}
 L(t)&=H(0)\cos(\sqrt K t)
     +\int_0^t\frac{\sin(\sqrt K(t-s))}{\sqrt K}\,[L''(s)+K L(s)]\,ds\\
     &\ge H(0)\cos(\sqrt K t).                                       \tag{5}
 \end{aligned}
$$
恒等式可用分部积分两次核查。限制 $t$ 的范围是为了让积分核非负。(5) 只和剩余独立噪声的方差、缩放幅度有关，与原检验个数和权重比无关。下一篇将使用 $t=\operatorname{atanh}|r_i|$。
