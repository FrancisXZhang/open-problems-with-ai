# 1043　两个指数相等或反序时的最佳渐近系数

2026-12-15。解析证明草稿，待独立复核。补齐 [1037](../1035-1039/1037-joint-rates.md) 中没有给出匹配上界的指数范围。这里仍要求 $\theta+6\xi<1/200$，只处理等权和特定的变化速度。一般双侧高斯 Simes 猜想仍未解决。

## 1　定理

固定 $H_0\ge1,\ c_0>0,\ \xi>0,\ \theta\ge0$，满足
$$
               \theta+6\xi<1/200 .
$$
令 $m\to\infty$，$\alpha=1-c_0m^{-\xi}$，$H_m=H_0m^\theta$，$t=\alpha/m$，$a=\Phi^{-1}(1-t/2)$。$Z\sim N_m(0,R)$，$R$ 是任意半正定相关阵。记 $p_i=2\Phi(-|Z_i|)$，
$$
       F=\Pr\{\exists k:\ p_{(k)}\le kt\},\quad
       V=\sum_{i<j}\rho_{ij}^2\sqrt{1-\rho_{ij}^2}.
$$
分别使用下面两种矩阵类 $\mathcal C_m$，并定义对应的常数 $A$。

| 类别 | 约束 | $A$ |
| --- | --- | --- |
| 逐行平方和 | $\max_i\sum_{j\ne i}\rho_{ij}^2\le H_m$ | $c_0H_0$ |
| 相关图最大度 | $\max_i\#\{j\ne i:\rho_{ij}\ne0\}\le H_m$ | $c_0H_0/2$ |

令 $\mathcal K$ 为 [1041 式 (1)](1041-critical-kernel.md) 的函数。则
$$
 \boxed{
 \begin{aligned}
 &\lim_{m\to\infty}
      \inf_{\substack{R\in\mathcal C_m\\ V>0}}
                \frac{(1-\alpha)(\alpha-F)}{t^2 a^2 V}\\
 &\quad=
 \begin{cases}
     4\log2\,(1-\theta-\xi),&\xi<\theta,\\
     \min\{(1-2\xi)\mathcal K(A),\,4(1-3\xi)\},&\xi=\theta,\\
     4(1-2\xi-\theta),&\xi>\theta .
 \end{cases}
 \end{aligned}} \tag{1}
$$
第一行已在 [1037 式 (2)](../1035-1039/1037-joint-rates.md) 证明。余下只讨论 $0\le\theta\le\xi$。三段极限分别固定各自的指数取 $m\to\infty$，未断言对随维数变化的指数一致。

## 2　两种矩阵类允许的代表大小

两类均满足逐行平方和条件，因此都可按 [1037 第 2 节](../1035-1039/1037-joint-rates.md) 选取 [1031](../1029-1034/1031-growing-margin.md) 的参数。若第二、三行的下界失败，可沿一列系统假设左侧比拟议常数少固定正数。于是 $\alpha-F\le 4t^2a^2 V/\delta$，$\delta=1-\alpha$，所以 [1031 第 2、3 节](../1029-1034/1031-growing-margin.md) 的归约和外部估计仍成立，那里只用 $z_{Kt}^2\le a^2$ 作上界。所有最终代表的质量倍数至多 $h=1+2 H_m$，故 $h\delta=O(1)$。

对 $C$ 类代表之间的对，以下保留一些对，用 $V_1$ 表示这些对的 $w_iw_j r_{ij}^2$ 之和，用 $g$ 表示它们的平均倍数上限，即 $(w_i+w_j)/2\le g$。

* 逐行平方和情形保留全部对。每组原标签的 $\sigma$ 直径至多 $2DK^{-4}$，故每位成员与同组其他成员的相关平方至少为 $1-4D^2 K^{-8}$。可取 $g=1+H_m/(1-4D^2 K^{-8})$。
* 最大度情形只保留两组之间所有原始跨组相关都非零的对。因两组内部各自成团，保留时两组合起来也成团，故 $g=(H_m+1)/2$。若有一条原始跨组相关为零，则两代表的绝对相关至多 $C'(s_i+s_j)$，$s_i,s_j$ 为原组直径。故未保留对的加权相关平方和至多 $C' K^2 M \sum_i s_i$，由 $r_{ij}^2\le C'(s_i+s_j)r_{ij}$ 逐行求和即可。此项已在 [1031 式 (5)](../1029-1034/1031-growing-margin.md) 的误差量级内。

于是按 [1031 式 (5)](../1029-1034/1031-growing-margin.md) 仍有
$$
        \frac{t^2 a^2}{\delta}(V-V_1)_+
            =o\left(t K^{-3/2}\sum_i s_i+S\right).
$$
若 $\theta=\xi$，则两类各自有 $\delta g\to A$。

## 3　所有保留对的下界

令 $\Gamma$ 为 (1) 中相应系数。对任一保留的非零相关对取子列，令 [1042](1042-critical-transfer.md) 中独立外部的 $B$ 满足 $\log B/\log m\to\zeta\in[0,\theta]$。$c/\delta\to1$，且 $h=O(m^\theta)$，所以 [1040](1040-critical-laws.md) 的条件成立。

若 $\theta<\xi$，则 $hc/B\to0$，由 [1040 式 (3)](1040-critical-laws.md)，有 $c K_\nu(w_i,w_j)\to4$，因此
$$
             \liminf (1-2\xi-\zeta)c K_\nu(w_i,w_j)
                    \ge4(1-2\xi-\theta)=\Gamma .
$$
若 $\theta=\xi$ 且 $\zeta>0$，则 $B\to\infty$，仍有 $hc/B\to0$，即得下界 $4(1-3\xi)$。若 $\theta=\xi$ 且 $\zeta=0$，由 $cg\to A$ 及 [1041 第 2 节](1041-critical-kernel.md)，得到下界 $(1-2\xi)\mathcal K(A)$。两种情况合并取较小者，因而所有子列都给出至少 $\Gamma$。

用 [1042 式 (1)](1042-critical-transfer.md) 得保留对的余量一致至少为
$$
                 (\Gamma-o(1))\,\frac{t^2a^2}{\delta} w_i w_j r_{ij}^2 .
$$
若某列对违反固定正误差，就可再提取上面所述子列，矛盾。未保留对用非负性。由 [1031 第 4 节](../1029-1034/1031-growing-margin.md) 求和，换成 $V_1$ 并用第 2 节的误差估计。特别地，总相关极小时，所有位置均在 $C$，对独立点的二次系数使用 [1042 式 (2)](1042-critical-transfer.md)，其余项为 $O(s^3)$。为吸收这个误差，可先用 [1030 式 (2)](../1029-1034/1030-uniform-pair.md) 和 [1031 第 3 节](../1029-1034/1031-growing-margin.md) 对所有对保留 $c' t^2 s^2$ 的粗下界，其中 $s^2$ 为代表间绝对相关的平方和且 $s\le t^3$。吸收趋零比例后再去掉未保留对。故 (1) 的下界成立。

## 4　由外部副本组达到系数 4 所对应的项

取一对相关 $r=t^3$ 的标准正态，各只取一项。把其余 $m-2$ 项分成每组 $k=\lfloor H_m\rfloor$ 项的独立组，最后一组可不足 $k$。每组内各项完全相同，且与该对独立。此构造满足两种行约束。合并外部副本后，$c=\delta+2t$，$B=t\sum v_l^2\sim k$，其中 $v_l$ 是各外部组大小，故 $\zeta=\theta$。此处取 $h=\max(1,k)$，$hc/B\to0$。

在 [1042](1042-critical-transfer.md) 的应用中，外部本身独立，单项质量倍数至多 $2D$，由 [297 式 (3)](../297-300/297-compatible-tuples.md) 得所需尾界。用 [1040 式 (3)](1040-critical-laws.md) 和 [1042 式 (2)](1042-critical-transfer.md)，单对系数乘 $\delta/(t^2a^2)$ 趋于 $4(1-2\xi-\theta)$。由 [1007 式 (2)](../1007-1009/1007-symmetric-deletion.md) 的单对余项 $O(r^4)$ 及 $V=r^2\sqrt{1-r^2}$ 得对应比值也趋于这个极限。这给出第三行匹配上界以及第二行中 $4(1-3\xi)$ 的上界。

## 5　由相关对的副本达到另一项

设 $\theta=\xi>0$。仍用 $r=t^3$，这次将这对中每个变量都取 $k$ 份，其他所有项独立且与两组独立。

* 逐行平方和情形取 $k=\lfloor H_m\rfloor$，每个非平凡行的平方和为 $k-1+kr^2\le H_m$。
* 最大度情形取 $k=\lfloor(H_m+1)/2\rfloor$，最大度为 $2k-1\le H_m$。

现在 $c=\delta+2kt$，$ck\to A$，$B=1-c$，$\zeta=0$。仍由 297 保证尾界。将 [1041 式 (2)](1041-critical-kernel.md) 和 [1042 式 (2)](1042-critical-transfer.md) 用于这对，$V=k^2 r^2\sqrt{1-r^2}$，同样忽略单对余项，得极限 $(1-2\xi)\mathcal K(A)$。与第 4 节的上界取较小者，即完成 (1)。

这两种构造的差别在于把副本分给外部还是分给相关对本身。分界上的两个上界都来自合法系统，无需假定它们总由其中某一个控制。
