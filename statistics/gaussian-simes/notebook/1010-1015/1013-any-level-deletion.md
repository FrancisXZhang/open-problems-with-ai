# 1013　每个固定水平下，单项删除归纳都有严格障碍

2026-12-15。解析证明草稿，待独立复核。结论处理一条辅助归纳式。以下构造均满足原双侧高斯 Simes 不等式。一般猜想仍未解决。

## 1　命题

任取 $0<b<1$。存在 $m_0(b)$，对每个被 4 整除的 $m\ge m_0(b)$ 和每个 $0<\alpha\le b$，下述**正定、全部非对角相关严格为正**的模型满足
$$
                \boxed{\qquad \max_{1\le i\le m} F_{-i}<F_m<\alpha .\qquad} \tag{1}
$$
这里 $F_m$ 是等权双侧高斯 Simes 检验的拒绝概率。$F_{-i}$ 指删除第 $i$ 项后保持总水平 $\alpha$，再把它平分给其余 $m-1$ 项的拒绝概率。允许根据相关矩阵和水平选择删去哪一项。

**构造。** 令 $n=m/2,\ t=\alpha/n,\ a=\Phi^{-1}(1-t/2)$。取 $n/2$ 个相互独立的标准高斯二元组，组内相关 $r=t^3$，每个坐标复制为两项，所得相关阵记为 $R$。以 $\varepsilon=t^{12}$ 构造
$$
             R'=(1-2\varepsilon^2)R+
                         \varepsilon^2\mathbf1\mathbf1^\top+\varepsilon^2 I .
$$
(1) 的概率均在 $R'$ 及它的相应主子阵下计算。矩阵随 $m,\alpha$ 改变。未要求同一个矩阵对所有水平都有效。这个构造的对称性保证所有 $F_{-i}$ 相同。

更精确地，沿任意所述 $m\to\infty,\ \alpha\to\lambda\in[0,b]$ 的序列，
$$
           \frac{F_m-\max_i F_{-i}}{t^8a^2}
                                  \longrightarrow\mathcal G(\lambda), \tag{2}
$$
其中 [1012 式 (1)](1012-deletion-sign.md) 给出 $\mathcal G$ 的正积分公式，
$$
                \mathcal G(\lambda)\ge\frac14\log(3^9/2^{14})>0.
$$

## 2　证明

先看 $R$，以 $F_m^0,F_{-i}^0$ 表示未扰动的概率。用 [1007 式 (2)](../1007-1009/1007-symmetric-deletion.md) 的密度展开，令 $C,C_{\rm del}$ 表示两模型的二阶余量系数。对所有充分大 $n$，
$$
 \begin{aligned}
      \alpha-F_m^0&=r^2 C+O(nr^4),\\
      F_m^0-F_{-i}^0&=r^2(C_{\rm del}-C)+O(nr^4).
 \end{aligned}
$$
这里 $nr^4=nt^{12}\le b t^{11}$，特别有 $(n/2)r^4\le1/2$。

原概率系统是以质量 $t$ 的代表为单位，删项系统则有一个代表只剩半份。对每个变动的相关对，[1008 式 (2)、(3)](../1007-1009/1008-all-deletions.md) 给出二阶系数。[1010 第 5 节](1010-deletion-limit.md) 证明
$$
       \frac{C}{(n/2)t^2 a^2}\longrightarrow A(1,1)>0,\qquad
       \frac{C_{\rm del}-C}{t^2a^2}\longrightarrow\mathcal G(\lambda)>0 .
$$
第一项为正来自 1010 的非负级数，$k=l=p=q=0$ 的项已严格为正。第二项的符号由 [1011](1011-deletion-transform.md) 和 [1012](1012-deletion-sign.md) 得到。故 $F_m^0<\alpha$ 且其与删项概率的差具有 (2) 的极限。

再使用 [1005 第 3 节](../1004-1006/1005-deletion-certificate.md) 的高斯耦合。任一所需概率从 $R$ 到 $R'$ 的改变量至多
$$
             4 m^2\varepsilon=16 n^2 t^{12}\le16b^2 t^{10}=o(t^8a^2).
$$
所以 (2) 保持，且完整系统的正余量仍在。若不存在统一的 $m_0(b)$，取违反 (1) 的 $m\to\infty$ 序列，再取 $\alpha$ 收敛的子列，便与上述两个正极限矛盾。

## 3　覆盖范围

给定任意单独的 $0<\alpha<1$，取 $b=\alpha$ 即得反向例子。这补齐了 [11 第 2 节](../001-050/11-dimension.md) 的高水平例子与 [1007](../1007-1009/1007-symmetric-deletion.md) 的小水平例子之间的空档。[1008](../1007-1009/1008-all-deletions.md) 给出了 5% 及十六项的具体正定证书，使用和本篇不同的数值参数。此处没有给出 $m_0(b)$ 的数值，也没有研究删项后再以其他方式分配权重的比较。
