# 1217　同时平均所有坐标置换与反号后的各阶平方和

2026-12-15。解析推导，待独立复核。以下估计适用于任意有限维数 $m\ge2$。允许所有相关边同时非零，无须预先分组。记 $U$ 为实对称矩阵，$U_{ii}=0,\ \|U\|_{\rm op}\le1$，定义
$$
 S=\sum_{i<j}U_{ij}^2,\qquad
 c_{mn}=\frac{(m/2)(m/2+1)\cdots(m/2+n-1)}{n!},\qquad
 B_{mn}=\frac{8 c_{mn}}{m(m-1)(m+2)}.
$$
取 $c_{m0}=1$。$h_j$ 为归一化概率型 Hermite 多项式。对多重指标 $\nu$ 记 $h_\nu(x)=\prod_i h_{\nu_i}(x_i)$。在总阶 $2n$，令
$$
 K_n(U)_\nu=\mathbb E_{I+U}h_\nu(X),\qquad |\nu|=2n,
$$
其中下标指定中心高斯协方差。记 $\Pi$ 为对所有带符号置换取平均的投影，也就是将含奇次坐标的分量消去，对剩下分量按指标排列取平均。维数与次数从上下文确定。则
$$
 \boxed{\qquad \|\Pi K_n(U)\|_2^2\le B_{mn}\,S^2,\qquad n\ge2.\qquad}  \tag{1}
$$
特别地，在第 $2n$ 阶（$n$ 固定），归一化后的常数 $B_{mn}$ 在 $m$ 很大时量级为 $m^{n-3}$。本篇不声称这一界在高维足够小。

## 1　内积的生成函数

若 $V$ 与 $U$ 满足相同的假设，作为零点附近幂级数，有
$$
 \sum_{n\ge0} z^n\langle K_n(U),K_n(V)\rangle
          =\det(I-zUV)^{-1/2}.                                        \tag{2}
$$
由 $\mathbb E_{I+tU}\exp(x^\top X-\|x\|^2/2)=\exp(t x^\top U x/2)$，总阶 $2n$ 的系数向量为 $t^nK_n(U)$，奇数总阶为零。取 $0<t<1$，$I+tU,I+tV$ 的谱均在 $(0,2)$，两个高斯密度对独立标准高斯密度之比都平方可积。利用 Hermite 完备性（见 [103](../101-141/103-symmetric-hermite.md)）作内积，左侧取 $z=t^2$。直接算这两个密度比的内积，令 $A=I+tU,\ D=I+tV$，结果为
$$
  \left[\det A\det D\det(A^{-1}+D^{-1}-I)\right]^{-1/2}
       =\det(I-t^2 UV)^{-1/2}.
$$
中间的矩阵正定，行列式恒等式由左右乘 $A,D$ 得到。由幂级数唯一性证得 (2)，也适用于 $I+U$ 或 $I+V$ 奇异时的系数。

令 $P$ 在带符号置换群中均匀分布，$V=PUP^\top$。则 $K_n(V)$ 由相应正交变换作用在 $K_n(U)$ 上得到，群平均是自伴幂等算子。故
$$
     \|\Pi K_n(U)\|_2^2
        =\mathbb E_P[z^n]\det(I-zUV)^{-1/2}.                            \tag{3}
$$
右边单个系数可以有符号。只有平均后才是平方和。

## 2　用复特征值估计

设 $T=UV$，其复特征值按代数重数记为 $\lambda_i$。即使不可对角化，行列式仍是 $\prod_i(1-z\lambda_i)$。由算子范数，$|\lambda_i|\le1$。取独立标准正态 $G_i$ 和 $W_i=G_i^2/\sum_j G_j^2$。由高斯长度与方向独立，
$$
 \mathbb E\prod_i W_i^{a_i}=
 \frac{\prod_i(1/2)_{a_i}}{(m/2)_n}
 \qquad\left(\sum_i a_i=n\right)
$$
其中括号下标为上升阶乘。这是将 $\prod G_i^{2a_i}$ 的期望除以 $\|G\|^{2n}$ 的期望得到。逐项展开可见
$$
 [z^n]\det(I-zT)^{-1/2}
      =c_{mn}\,\mathbb E_W\left(\sum_i\lambda_i W_i\right)^n .
$$
因 $|\sum\lambda_i W_i|\le1$，对 $n\ge2$，右边绝对值至多为
$$
 c_{mn}\frac{|\operatorname{tr}T|^2+2\sum_i|\lambda_i|^2}{m(m+2)}
  \le c_{mn}\frac{|\operatorname{tr}T|^2+2\|T\|_F^2}{m(m+2)} .         \tag{4}
$$
最后一步可对 $T$ 作复酉三角化，直接看对角线元素的平方和。这里未将可能不对称的 $UV$ 视为实对称矩阵。

## 3　两个平均

带符号置换消去 $V^2$ 平均中的非对角元，故 $\mathbb E_P V^2=(2S/m)I$，从而
$$
 \mathbb E_P\|UV\|_F^2
       =\mathbb E_P\operatorname{tr}(U^2 V^2)=4S^2/m.
$$
另一方面 $\operatorname{tr}(UV)=2\sum_{i<j}U_{ij}V_{ij}$。任意两条不同无向边相乘，在至少一个顶点上出现奇数次反号，故平均为零。对固定边有 $\mathbb E_P V_{ij}^2=S/\binom m2$，于是
$$
       \mathbb E_P(\operatorname{tr}(UV))^2=4S^2/\binom m2.
$$
在 (3) 中用 (4) 再代入这两式即得 (1)。例如 $m=4$ 时 $B_{4n}=(n+1)/9$。

## 4　检验事件的展开

用 $f$ 表示等权双侧 Simes 接受指示，$M_n$ 为在独立高斯测度下 $f$ 的总阶 $2n$ 系数向量。则 $\Pi M_n=M_n$。写 $\delta=1-\alpha$，$F_R$ 为协方差 $R$ 下的拒绝概率。当 $R=I+\rho U,\ 0\le\rho<1$ 时，
$$
      \alpha-F_R=\sum_{n\ge2}\rho^n\langle M_n,\Pi K_n(U)\rangle.       \tag{5}
$$
由前述平方可积展开得等式。零阶为独立接受概率 $\delta$，二阶因 $U$ 无对角且 $f$ 逐坐标为偶而为零。由 Parseval，
$\sum_{n\ge1}\|M_n\|_2^2=\alpha\delta$。这会在 [1219](1219-radial-bound.md) 中用于尾部。式 (5) 尚未确定总和的符号。
