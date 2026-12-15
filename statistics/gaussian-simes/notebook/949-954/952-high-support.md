# 952　高次项的平方和与级数余项

2026-12-15。解析证明草稿，待独立复核。沿用 [950](950-chaos-moment.md)。设 $0<\epsilon\le10^{-4}$，写 $B=A/(8\epsilon)$，$x=128\epsilon$。由齐次性 $16^n b_{\mathcal S,n}(A)=x^n b_{\mathcal S,n}(B)$。以下均取 $3\le k\le n,\ k\le N$。

## 1　两条边去掉后的平方和

令 $j=k-2\ge1$。将证
$$
 \sum_{|\mathcal S|=k} b_{\mathcal S,n}(B)\le D_k N^{1+3j/4},\qquad
 D_k=\frac{81 k(k-1)}{128}\,e^{1+j/4}
                               \frac{(2/j)^{j/4}}{\sqrt{j!}} . \tag{1}
$$

由 [944 第 3 节](../942-948/944-block-coefficients.md) 的有序两边等式，对固定组支撑 $\mathcal S$，将所有 $c_d(B)$ 视为一个向量。两次求导产生的系数至多 $(2n)^2/[n(n-1)]\le6$。记 $E(\mathcal S)$ 为两端坐标在这些组中且属于不同组的边集，$G(e)$ 为一条边触及的两组。固定 $e,f$ 后，$d\mapsto d'=d-\delta_e-\delta_f$ 是单射，且 $\mathcal S(d')\cup G(e)=\mathcal S$。由向量的三角不等式及 $|B_eB_f|\le(B_e^2+B_f^2)/2$，两边可交换，得到
$$
 b_{\mathcal S,n}(B)\le
    6\sum_{e\in E(\mathcal S)} B_e^2
       \sum_{f\in E(\mathcal S)}
       \left(\sum_{d:\,d'\ge0} |c_{d'}(B)|^2\right)^{1/2}.
$$
内层 $d$ 仍限原支撑和次数。对固定 $e$，每个根号可用下式代替，
$$
                 T_{\mathcal S,e}=
       \left(\sum_{h:\,\mathcal S(h)\cup G(e)=\mathcal S}
                                  |c_h(B)|^2\right)^{1/2}.
$$
这是把所有可能次数放宽到一起。第二条边的选择数为 $9k(k-1)/2$。

在 944 式 (1) 中，给 $G(e)$ 两组取概率 1，其余组取 $p=\sqrt{j/(2N)}$。则
$$
        \sum_{\mathcal S\supseteq G(e),\,|\mathcal S|=k}
                    T_{\mathcal S,e}^2\,p^j\le e^{2+j/2}.
$$
事实上每个 $h$ 只能对应一个 $\mathcal S$，而需要在两组外取到的组数恰好为 $j$。用 $\binom{N-2}{j}\le N^j/j!$ 和 Cauchy–Schwarz 得
$$
    \sum_{\mathcal S\supseteq G(e),\,|\mathcal S|=k}T_{\mathcal S,e}
           \le N^{3j/4} e^{1+j/4} (2/j)^{j/4}/\sqrt{j!}.
$$
最后用 $\sum_e B_e^2\le3N/128$，乘上 $6\cdot9k(k-1)/2$ 即得 (1)。

## 2　三组但至少四次协方差因子

由 $D_3<16$，在 950 式 (2) 中对 $k=3,\ n\ge4$ 求和，并使用 $N^{-17/16}\le N^{-7/8}$，贡献至多
$$
            E_{3+}= 32(3h)^{45/16}\frac{x^4}{1-x}\,N^{-7/8},
                   \qquad h=6.3\alpha . \tag{2}
$$
$k=n=3$ 的部分已在 [951](951-low-support.md) 另算。

## 3　至少四组

对 $4\le k\le N$，(1) 配合 950 式 (2)，对 $n\ge k$ 求和。先有 $N$ 的因子 $N^{1+3(k-2)/4-15k/16}=N^{-7/8-3(k-2)/16}$。用 $N\ge k$，该 $k$ 的总贡献至多 $N^{-7/8}T_k$，其中
$$
        T_k=2^{k-2}D_k h^{15k/16} k^{3k/4+3/8}\frac{x^k}{1-x}.
$$
将右边的数列定义到所有 $k\ge4$。有
$$
        \frac{D_{k+1}}{D_k}
             \le\frac{k+1}{k-1}(2e)^{1/4}(k-2)^{-3/4} .
$$
这由 (1) 直接相除，用 $(j/(j+1))^{j/4}\le1$ 和 $j+1\ge j$。又 $(1+1/k)^{3k/4+3/8}\le e^{27/32}$，从而
$$
 \frac{T_{k+1}}{T_k}
 \le 2\cdot\tfrac53(2e)^{1/4}(5/2)^{3/4}e^{27/32}\,x h^{15/16}
       <24\, x h^{15/16}<1/8 .
$$
因为 $x\le128/10000,\ h\le0.315$。因此全部 $k\ge4$ 的贡献不超过 $(8/7)N^{-7/8}T_4$。用 $D_4<25$，上界为
$$
       E_{4+}=\frac87\,100 (4h)^{15/4}4^{-3/8}
                                   \frac{x^4}{1-x}\,N^{-7/8}. \tag{3}
$$
有限常数的核验见 [953](953-equal-comparison.md)。
