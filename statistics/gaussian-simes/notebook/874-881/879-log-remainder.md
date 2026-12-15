# 879　用联合矩改进两种余项界

2026-12-15。解析证明草稿，待独立复核。用 [878](878-disjoint-moments.md) 的 $t_i,\delta,d,y_i,\ell$，并令
$$
 A=R-I,\quad B_{ij}=|A_{ij}|,\quad
 \epsilon=\|A\|_{\rm op},\quad b=\|B\|_{\rm op},\quad
 \theta=1/(32\ell),\quad Q_\theta=\sum_{i\ne j} A_{ij}^2(y_i y_j)^{1+\theta}.
$$
置 $\rho=\min(\epsilon/\sqrt d,b)$，$\eta=\ell^4\rho$。若 $2^{90}\eta\le1/2$，则
$$
 \boxed{\quad
 \left|\alpha-F-\sum_h(\alpha-F_h)\right|
 \le 2^{271}\delta\,\eta\,Q_\theta .
 \quad} \tag{1}
$$
这里 $F,F_h$ 如 [858](../853-861/858-star-reduction.md)。总有 $\epsilon\le\rho$，故各相关阵均正定且允许用该篇的完全星形消去。$\epsilon=0$ 时显然，下设 $\epsilon>0$。

固定边数 $n\ge3$，只考虑支撑 $J$ 大小 $k\ge3$、$\sum\nu_i=2n$、$\nu_h<n$ 的全偶项，$h=\max J$。权重按从大到小编号。用 878 的 $s$ 和 $x_i$，故 $x_i\le4n y_i$ 且
$$
 |P_\nu|\le\delta\,2^{42n}\ell^{2n}\prod_{i\in J}x_i^{1-\theta}.
 \tag{2}
$$
先证固定 $n$ 的余项绝对值之和至多
$$
 \delta\,2^{90n}\eta^{n-2}Q_\theta . \tag{3}
$$
当 $n\ge4$ 时有 $\ell^{2n}\le\ell^{4(n-2)}$。当 $n=3$ 时只有三角形，此时使用 [876 式 (2)](876-scaled-remainder.md)，即没有 $\ell^{2n}$ 的投影界。

## 1　保留相关正负号

先以 $\rho_s=\epsilon/\sqrt d$ 代 $\rho$。当 $\nu_h=n-1$，沿用 876 第 3 节的三角形与剩余星形分解。由于 $Q_{1/16}\le Q_\theta$，且其中 $K$ 的 Frobenius 范数至多 $\rho_s$，该项对每个 $n$ 都至多为 $\delta\,2^{62n}\rho_s^{n-2}Q_\theta$。这也处理了 $n=3$。

若 $\nu_h\le n-2$，必有 $n\ge4$。对 $e=\{i,j\}\subset J\setminus\{h\}$，因 $y_h\le\min(y_i,y_j)$，有
$$
 (y_i y_j)^{1-\theta} y_h^{4\theta}\le(y_i y_j)^{1+\theta}.
$$
由 (2)，取出端点因子并使用 $x_h^{4\theta}\le(4n y_h)^{4\theta}$，有
$$
 |P_\nu|\le\delta\,2^{42n}\ell^{2n}(4n)^3
     (y_i y_j)^{1+\theta}\prod_{l\in J\setminus e}x_l^{1-5\theta}.
 \tag{4}
$$
取 $M=A/(4\epsilon)$。在 [854](../853-861/854-random-submatrix.md) 的随机子阵中，对 $e$ 内取 $p_l=1$，其余取 $p_l=x_l^{1-10\theta}$。由 878 式 (3)，$\sum p_l^2\le2+4e_{\rm nat} n$，其中 $e_{\rm nat}=\exp(1)$。

固定 $k,e$，对 $J$ 内任一无序对 $f$，令 $\nu'=\nu-\mathbf1_e-\mathbf1_f$。按 854 第 2 节的计数，
$$
 \begin{aligned}
 \sum_{\nu,f}|c_{\nu'}(M)|^2
          \prod_{l\in J\setminus e}x_l^{1-10\theta}
      &\le k^2\exp(2+4e_{\rm nat} n),\\
 \sum_{\nu,f}\prod_{l\in J\setminus e}x_l
      &\le k^2 2^n\frac{(4n/d)^{k-2}}{(k-2)!}
       \le k^2 2^n\exp(4n)d^{-(k-2)} .
 \end{aligned}
$$
第二行用 $\sum x_i\le4n/d$。由 Cauchy–Schwarz，两个平方根相乘给出
$$
 \sum_{\nu,f}|c_{\nu'}(M)|\prod_{l\in J\setminus e}x_l^{1-5\theta}
 \le 2^{17n}d^{-(k-2)/2}.
$$
由 [855 第 2 节](../853-861/855-two-edge-derivatives.md) 对避开 $h$ 的边求两次导数，代入 (4)。因 $\epsilon^{n-2}d^{-(k-2)/2}\le\rho_s^{n-2}$，此情形的合计至多
$$
 (2n)^2 n\,4^{n-2}2^{17n}\delta\,2^{42n}\ell^{2n}
         (4n)^3 Q_\theta \rho_s^{n-2}.
$$
与三角形情形相加得到 (3) 的第一种版本。

## 2　逐项取绝对值后的算子范数

现在以 $b$ 代 $\rho$。对于 $n=3$，用 876 式 (2) 保留三个顶点的指数 $7/8$，如 [877 第 1 节](877-circuit-remainder.md) 标记三角形的 $ha,ab'$。两条边共用的顶点 $a$ 需要 $1+\theta$，不足的 $1/8+\theta$ 可从 $h$ 的 $7/8$ 中取出，因为 $7/8-(1/8+\theta)\ge(1+\theta)/2$ 且 $y_h\le y_a$。令 $C_{ij}=B_{ij}(y_i y_j)^{(1+\theta)/2}$。三角形合计用 $\operatorname{tr}(C^2B)\le Q_\theta b$，每图的阶乘系数为 $\sqrt{8}$，故有 (3)。

以下 $n\ge4$。用 877 的主分量、标记边和 $m_i$。顶点 $i$ 在两个标记边上共出现 $m_i$ 次，$m_h\le1$。权重由 877 式 (3) 改为
$$
 \prod_{i\in J}x_i^{1-\theta}
 \le (4n)^5 \prod_{i\in J} y_i^{m_i(1+\theta)/2}
              \prod_{\substack{i\notin\text{主分量}\\ i\in J}}
                                      x_i^{1-5\theta}.
$$
理由是 $m_i=2$ 的每个位置需补 $2\theta$，至多两个此类位置。用掉 $h$ 的 $4\theta$ 后仍有 $1-5\theta\ge(1+\theta)/2$。主分量的闭路求和仍至多 $Q_\theta b^{l-2}$，其中 $l$ 为该闭路长度。

其余每个分量的前两个顶点 $i,j$ 互异。因
$$
 x_i^{1-5\theta}x_j^{1-5\theta}\le
                  (x_i^{2-10\theta}+x_j^{2-10\theta})/2 ,
$$
每个这样的长度 $l$ 的闭路求和至多为
$$
 \sum_i x_i^{2-10\theta}(B^l)_{ii}
 \le 4 e_{\rm nat} n\, b^l .
$$
此处再用 878 式 (3)。对 $c$ 个分量按 877 第 3 节求和，总量至多
$$
 \delta\,2^{42n}\ell^{2n}(4n)^5\,4^n 2^n n^2 Q_\theta b^{n-2}
   \sum_{c\ge1}\frac{(4 e_{\rm nat}n)^{c-1}}{(c-1)!}.
$$
最后的和为 $\exp(4 e_{\rm nat} n)\le(11/4)^{11n}\le 2^{17n}$。这给出 (3) 的第二种版本。

## 3　求和

选择 $\rho_s,b$ 中较小的一个。上面两种证明各自只要求所选版本满足小量条件。由 (3)，从 $n=3$ 作几何求和得到 (1)。
