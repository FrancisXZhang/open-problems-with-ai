# 887　星形归约的误差界不再依赖水平或维数

2026-12-15。解析证明草稿，待独立复核。沿用 [884](884-log-spectrum.md) 的加权双侧高斯检验、星形模型 $F_h$，以及
$$
 A=R-I,\quad \epsilon=\|A\|_{\rm op},\quad
 \delta=1-\alpha,\quad d^2=\delta^2+\alpha^2\sum_i w_i^2,\quad
 \ell=\log(e/d),\quad \theta=1/(32\ell),\quad
 Q_\theta=\sum_{i\ne j}A_{ij}^2(\alpha^2 w_i w_j/d^2)^{1+\theta}.
$$
本篇的改进在于控制相对误差的系数不再含 $\ell$。星形余量下界仍有一个单独的条件。

## 1　误差界

若 $2^{140}\epsilon\le1/2$，则
$$
 \boxed{\quad
 \left|\alpha-F-\sum_h(\alpha-F_h)\right|
 \le 2^{421}\delta\,\epsilon Q_\theta .
 \quad} \tag{1}
$$
若 $\epsilon=0$，结论显然。否则按 [884 第 2 节](884-log-spectrum.md) 消去星形后，用该篇式 (3) 的两次求导。固定 $n\ge3$，乘上 [886 式 (1)](886-averaged-projection.md) 的投影界，再用 886 式 (4) 取出 $C_e C_f$。此后放宽支撑限制。由 886 式 (3)，[883 式 (1)](883-signed-marks.md) 可直接使用。每阶余项绝对值合计至多为
$$
 \delta\, 2^{50n}\,2^n(4\epsilon)^{n-2}
        \,2^{36n}(4n)^3\,2^{44n} Q_\theta
 \le\delta\,2^{140n}\epsilon^{n-2}Q_\theta .
$$
这里 $(4n)^3\le2^{4n}$ 对 $n\ge3$ 成立。由公比条件求和得到 (1)。

## 2　两个可同时检验的条件

若
$$
 \boxed{\qquad
 \epsilon\le 2^{-447},\qquad
 \max_h\left(\sum_{j<h} A_{hj}^2\right)^{1/2}
      \le 2^{-48}/\ell ,
 \qquad} \tag{2}
$$
则
$$
 \boxed{\quad
 \alpha-F\ge 2^{-26}(1-\alpha)Q_\theta .
 \quad} \tag{3}
$$
这里按权重从大到小编号。第二个条件只控制每个中心与先前指标的相关平方和。由 [875](../874-881/875-stronger-star.md)，星形余量之和至少为 $2^{-25}\delta Q_\theta$。第一个条件保证 (1) 右侧至多 $2^{-26}\delta Q_\theta$。相减得 (3)。若有非零相关，右侧严格为正。

## 3　仅按项数给出的半径

因每个部分行的 Euclidean 范数至多为 $\epsilon$，由 884 第 1 节的配方，
$$
 \boxed{\quad
 \|R-I\|_{\rm op}
 \le \min\left\{2^{-447},\
      \frac{2^{-48}}{1+\tfrac12\log(m+1)}\right\}
 \quad} \tag{4}
$$
就足以同时覆盖给定 $m$ 的全部正权重与全部水平。若知道 $v=\sum_i w_i^2$，还可把 $m$ 换成 $1/v$。上述常数极小。虽然对 $1+\tfrac12\log(m+1)\le2^{399}$，(4) 中取到的是第一项，但任意有限 $m$ 没有统一的上限。因此 (4) 仍不能给出与项数无关的正半径。

若只要求 $\alpha$ 在固定的上限 $\alpha_0<1$ 以下，可在 (4) 中用 $1+\log(1/(1-\alpha_0))$ 代替分母。先前 [867](../862-868/867-spectral-radius.md)、[872](../869-873/872-uniform-weights.md)、[880](../874-881/880-two-radii.md) 及 [884](884-log-spectrum.md) 中的条件仍可独立使用。
