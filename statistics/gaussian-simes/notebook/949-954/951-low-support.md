# 951　两组的全部次数及三组的首项

2026-12-15。解析证明草稿，待独立复核。沿用 [950 式 (2)](950-chaos-moment.md) 的记号。以下两部分是低次误差的主要来源。

## 1　仅涉及两组

固定两组 $G,H$，令 $C=A_{GH}$ 是它们之间的 $3\times3$ 块，$\rho=\|C\|_{\rm op}\le\epsilon$。写 $\rho_1,\rho_2,\rho_3$ 为三个奇异值。将这两组的联合扰动矩阵记为
$$
          D=\begin{pmatrix}0&C\\ C^{\mathsf T}&0\end{pmatrix}.
$$
给参数 $x$ 取充分小的值。对 $I+xD$ 相对于独立高斯的密度比，按 [944 第 1 节](../942-948/944-block-coefficients.md) 作平方积分，得到
$$
              \det(I-x^2 D^2)^{-1/2}=\prod_{i=1}^3(1-x^2\rho_i^2)^{-1}.
$$
左侧按 Parseval 展开，$x^{2n}$ 的系数为这两组上总次数 $2n$ 的全部 Hermite 系数平方和，因为单个系数关于协方差扰动是 $n$ 次齐次的。只取 950 中允许的指标不会增大平方和。因此
$$
 b_{\{G,H\},n}(A)^2\le \binom{n+2}{2}\rho^{2n}
                                      \le(n+1)^2\rho^{2n}.
$$
用 $\sum_{n\ge2}(n+1)(16\epsilon)^{n-2}\le4$ 以及
$$
           \sum_{G<H}\|A_{GH}\|_{\rm op}^2
               \le\tfrac12\|A\|_F^2\le(3N/2)\epsilon^2 ,
$$
得到 950 式 (2) 中全部 $k=2$ 的贡献上界
$$
                 E_2=1536\,J_2 N\epsilon^2 . \tag{1}
$$
若组数不足，实际贡献为零，后文也采用这一约定。

## 2　三组各有两次

固定三个组 $G,H,K$。总次数 6 且各组次数为正偶数时，每组恰好两次。生成函数 $\exp(\sum_e A_e x^{\delta_e})$ 中每一项对应三条边。每组内的协方差扰动均为零，故三条边必须各连一对不同的组，恰构成三角形。由展开可知，只需要取以下乘积的系数，
$$
     (x_G^{\mathsf T}A_{GH}x_H)(x_H^{\mathsf T}A_{HK}x_K)
                            (x_K^{\mathsf T}A_{KG}x_G).
$$
对固定多指标 $d$，未归一化的单项式系数至多有 8 项相加，因为每组内两个坐标分配给两条边至多有两种方式。恢复 Hermite 系数还要乘 $\sqrt{d!}\le\sqrt8$。用 Cauchy–Schwarz 对每个系数取平方上界，再对不同多指标求和，得到
$$
 b_{\{G,H,K\},3}(A)\le8 B_{GH}B_{HK}B_{KG},
                    \qquad B_{GH}=\|A_{GH}\|_F .
$$
这里的 $B$ 是非负对称矩阵，$B_{GG}=0$。对无序三元组求和，
$$
        \sum_{|\mathcal S|=3}b_{\mathcal S,3}(A)
       \le \tfrac86\operatorname{tr}(B^3)
       \le \tfrac86\|B\|_F^3
       \le 7N^{3/2}\epsilon^3 .
$$
最后用 $\|B\|_F=\|A\|_F\le\sqrt{3N}\epsilon$。故 950 式 (2) 中 $k=n=3$ 的贡献上界为
$$
                     E_{33}=7\cdot16^3 J_3 N^{3/2}\epsilon^3 . \tag{2}
$$
本篇不要求每个坐标的次数为偶数，按整组的次数计。
