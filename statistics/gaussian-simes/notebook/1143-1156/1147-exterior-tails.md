# 1147　低水平时保留任意有限个外部项

2026-12-15。解析证明草稿，待独立复核。用 [1143](1143-exterior-cutoffs.md) 的记号，$a\to\infty$，$w\ge\mu>0$，组内调号后直径趋零。外部项数至多为固定 $k$，任一外部项与任一组内项的相关绝对值至多为固定 $h<1$。将证可用组内一个成员作代表 $X$ 使 $\Pr(F)\le\Pr(F_X)$ 最终成立，且组内未完全重合时严格。

## 1　单组余量及损失

采用 [1098](../1098-1107/1098-group-radius.md) 的组内尺度 $u$ 与代表 $X$。取
$$
   \eta=(1-h)^2/1000,\qquad \tau=1-\eta,\quad
   \sigma=\eta/100,\qquad T=(1+2\eta)a,\qquad q_0=G(T)/\alpha .
$$
最终组内 $s_{il}=\sqrt{1-\operatorname{Corr}(Z_i,Z_l)^2}\le\sigma$。令 $H_i=Z_i-X,\ L=\sum_i\pi_i |H_i|$，则 $\sum_i\pi_i\operatorname{sd} H_i\le3u$。$A_+$ 表示只靠组内与 $X$ 同号的成员成功，使用原权重。令 $A_0=\{x\ge c\}$，则
$$
         S_0=\Pr(A_0)-\Pr(A_+)
                 \ge\alpha\mu u e^{-20\sigma^2 a^2}/25 .            \tag{1}
$$
这里只对一个组使用 1098，其他项不进入它的证明。具体而言，该篇在 $x=2a$ 处只需 $G^{-1}(\alpha w/2)\le1.1a$，在余量积分中只用该组的 $w,\pi_i$ 和不小于 $a$ 的门槛。

写 $D=\{\exists j\in B:\ |Y_j|\ge a\}$。逐样本有
$$
 \mathbf1_F-\mathbf1_{F_X}-\mathbf1_{A_+}+\mathbf1_{A_0}
 \le \mathbf1_{A_0\setminus A_+}\mathbf1_D
    +\mathbf1_{F\setminus F_X}\mathbf1_D
    +\mathbf1_{\{\text{组内单独成功}\}\setminus A_+}.                \tag{2}
$$
在 $D^c$ 时两检验都只能依靠组内成员。在 $D$ 上若 $A_0$ 成立则 $F_X$ 成立，否则前两项之差至多为 $\mathbf1_{F\setminus F_X}$，得到 (2)。

最后一项的期望至多为 $C\alpha u e^{-10a^2}$。用 [1114 第 4 节](../1108-1115/1114-all-levels-tight.md) 的删反号法，翻转后组内观测为 $\rho_i x+V_i$，$\rho_i\ge1/2$，$V$ 与 $x$ 独立。反号入选权重占该成功集的比例至多为
$$
       M=\alpha w\sum_i\pi_i\mathbf1_{\{|V_i|\ge a\}}/G(|V_i|).
$$
当 $M\le1/2$，删掉它们并将 $x$ 增加 $4M/a$ 即可同号成功，因门槛提升至多 $2M/a$。固定残差时 $A_+$ 随 $x$ 单调。故代价至多 $(2+4/a)\mathbb EM$，用 [1099 式 (4)](../1098-1107/1099-isolated-crossings.md) 即得。

第一项期望至多为
$$
               C e^{-90\eta a^2}(S_0+\alpha u).                     \tag{3}
$$
对每个 $j$ 用 [1101 第 2 至 3 节](../1098-1107/1101-missing-crossings.md) 的式 (2)，将该处 $X_E$ 取为 $Y_j$，$|Y_j|\ge a$ 蕴含 $|Y_j|\ge\tau a$。说明该引用所需的权重条件如下。只用组 $A$ 的权重下限 $\mu$ 来估计 $c$、$|X|>(1+\eta)a$ 时同号失败的概率、删掉组内例外项的损失和 $A_+\setminus A_0$ 的概率。这些分别来自 1099 式 (3)、(5)、1101 式 (5) 和 [1100 第 3 节](../1098-1107/1100-joint-crossings.md)，全部只对该组计算。另一变量仅作为相关绝对值至多 $h$ 的标准正态来作二维正交分解，未用它单独成功的门槛，也未用它的权重。

## 2　原检验额外成功的窄区间

考虑 (2) 的第二项。$F_X$ 失败保证 $x<z_Q\le c\le(1+\eta/4)a$。若 $x<\tau a$ 或 $z>T$，成功集的每个入选组员均有 $|H_i|\ge\eta z/4$。按 1143 第 2 节，取 $b=a$，其概率至多为 $C\alpha u e^{-10a^2}$。这里可让组内直径进一步趋零，使该节的小方差条件成立。余下
$$
    \tau a\le x<c,\quad a\le z\le T,\quad wp+v(Q)\ge q_0,\quad
                        q_0^{-1}\le C e^{3\eta a^2}.
$$
最后一式由 1099 式 (3)。现在取一个 $|Y_j|\ge a$ 的外部项。

若 $p\ge q_0/2$，则 $L\ge p(z-x)$，于是
$$
                  z_Q-2L/q_0\le x<z_Q .                            \tag{4}
$$
若 $p<q_0/2$，则 $v(Q)\ge q_0/2$，$p<1/2$。用 $\lambda(a)=g(a)/G(a)\le2a$，
$$
        z-x\ge z-z_Q\ge w(1-p)/\lambda(a)\ge\mu/(4a),\qquad
        p\le4aL/\mu.
$$
由于 $Q$ 单独失败，这次指定一个 $j\in Q$ 使 $|Y_j|<b_Q=G^{-1}(\alpha v(Q))$。由 $\lambda\ge a$ 和 $\log(1+r)\le r$，
$$
        b_Q-8L/(\mu q_0)\le z\le |Y_j|< b_Q,\qquad
        b_Q\le T+(\log 2)/a\le2a .                                 \tag{5}
$$
这里用 $b_Q-z\le wp/(a v(Q))$。小权重带来的区间落在外部坐标上。

## 3　二维积分

对任一对 $(X,Y_j)$ 记有符号的坐标为 $(v,y)$。当 $|v|,|y|\ge\tau a$，联合密度至多为
$$
       C a\alpha e^{-200\eta a^2}
              \exp\!\left(-\frac{(|y|^2-a^2)_+}{2(1+h)}\right)
              \quad\text{在 }|y|\ge a\text{ 时}.
$$
这是用 $v^2+y^2\ge2\tau^2 a^2+(y^2-a^2)_+$，再用 1100 式 (5) 的指数余量。在 $|v|\le c$ 上，向这两个坐标投影得到
$$
           L\le C(a+|y|)u+K,\qquad \mathbb E K\le Cu ,
$$
$K$ 是独立于这两个坐标的非负量，取各高斯正交余项绝对值的加权和即可。投影系数界只依赖 $h$。

对 (4) 固定 $y,K$，用上述 $L$ 上界得到 $v$ 的总长度上界 $4(C(a+|y|)u+K)/q_0$，再乘密度界积分。指数因子的积分及其一次矩在 $|y|\ge a$ 上有多项式上界。对 (5) 先用 $|y|\le2a$，固定 $K$ 后 $y$ 的长度至多 $C(au+K)/q_0$，$v$ 的长度至多 $2c$。两种估计对有限个 $Q,j$ 求和，吸收多项式与 $q_0^{-1}$ 后得到
$$
                  \Pr(F\setminus F_X,D)\le C\alpha u e^{-100\eta a^2}.
$$
代回 (2)，由 $20\sigma^2<\eta$ 和 (1)，最终 $\Pr(F)\le\Pr(F_X)-S_0/2$。若 $u=0$ 则事件相同，若 $u>0$ 则严格。该比较没有要求外部各项之间的相关远离 $\pm1$。
