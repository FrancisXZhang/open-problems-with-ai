# 1080　任意正相关绝对值下限与增长的独立组

2026-12-15。解析证明草稿，待独立复核。这里给出组大小随总项数增长的范围。显著性水平上限可为任意固定的 $\beta<1$。本篇使用 [1077](1077-forced-groups.md) 的高阶矩与 [1078](1078-group-shares.md) 的逐项界，不依赖 [1079](1079-group-sizes.md) 中的数值表。

## 1　结论

固定 $0<c<1,\ 0<\beta<1$。考虑任意有限个联合标准高斯边际，分成任意多个相互独立的组。每组内部所有相关绝对值至少为 $c$，允许奇异。对等权检验，若最大组大小 $d_m$ 满足
$$
          \boxed{\qquad d_m=o\left(
             \frac{m^{\,2c/(1+c)}}{\sqrt{1+\log m}}\right),\qquad} \tag{1}
$$
则总项数 $m$ 充分大时，双侧高斯 Simes 不等式对**全部** $0<\alpha\le\beta$ 同时成立。等号恰在每组秩为 1 时取得。

例如 $c=1/2$ 时，任意固定 $\theta<2/3$ 都允许 $d_m\le m^\theta$。$c=0.8$ 时相应指数为 $8/9$。这是充分条件，未证明为临界指数，也没有给出通用起始项数。各组不需要等大。

更一般地，记 $w_*=\min_i w_i>0$，$h=\max_D w(D)$，其中 $D$ 遍历各组。设
$$
              p=\frac{1-c}{1+c},\qquad q=1/p>1.
$$
存在仅依赖 $c,\beta$ 的正数 $\varepsilon$，使以下条件足够，
$$
        \boxed{\qquad \frac{h\sqrt{1+\log(1/w_*)}}{w_*^p}
                              \le\varepsilon .\qquad} \tag{2}
$$
等权时代入 $w_*=1/m,\ h=d_m/m$ 即得 (1)。

## 2　正向余量

固定一行，沿用 1078 的 $V,a,D,C_0$，其中 $D$ 在后文表示条件正向余量。令
$$
       a_0=G^{-1}(\beta),\qquad T=G^{-1}(\alpha w_*),\qquad
       M=1+\log(1/(\alpha w_*)),\qquad L_i=\sum_{j\text{ 同组}}l_j .
$$
这里 $a_0>0,\ a_0\le a\le T$。以下各正数 $C_1,C_2,\ldots$ 只依赖 $c,\beta$。取 1078 第 2 节的 $B=a_0,\ S=T/a_0,\ \mu=1,\ L=\lambda(a_0)/2$。因 $X\le T$，中位数条件成立。于是
$$
         D\ge C_1 T^{-2}e^{-pT^2/2}\frac{w_*}{V}L_i .
$$
由 $G(x)\le e^{-x^2/2}$ 得 $T^2\le 2\log(1/(\alpha w_*))$ 且 $e^{-pT^2/2}\ge(\alpha w_*)^p$。利用 1077 式 (2) 和 $\mathbb E(1/V)\ge1/\mathbb E V$ 对组外数据积分，
$$
            \mathbb E D\ge C_2 \frac{\alpha^p w_*^{1+p}}{h M} L_i .
                  \tag{3}
$$

## 3　反向代价

1078 式 (1) 中 $a\ge a_0>0$，故
$$
 E(a)\le C_3 a^{-1}e^{-q a^2/2}.
$$
由 $\lambda(a)\le a+1/a$，有 $e^{-a^2/2}\le C_4 aG(a)$。又 $G(a)=\alpha V$，$a\le T\le\sqrt{2M}$。于是
$$
 E(a)\le C_5 M^{(q-1)/2}\alpha^q V^q .
$$
此处要保留 $V^q$ 的完整幂次。对外部数据取期望，用 1077 式 (3)，得到
$$
          \mathbb E C_0\le C_6 M^{(q-1)/2}\alpha^q h^q L_i .
                    \tag{4}
$$

## 4　统一水平

若组内秩大于 1，则 $L_i>0$，用 (4) 除以 (3)，利用 $p(1+q)=1+p$，
$$
 \frac{\mathbb E C_0}{\mathbb E D}
       \le C_7\alpha^{q-p}\left(\frac{h\sqrt M}{w_*^p}\right)^{q+1}.
$$
因 $0<\alpha\le\beta<1$，
$$
   M\le (1+\log(1/\alpha))(1+\log(1/w_*)),\qquad
   \sup_{0<x\le\beta}x^{q-p}(1+\log(1/x))^{(q+1)/2}<\infty .
$$
所以 (2) 左侧的 $q+1$ 次方乘某个固定常数就控制了比值。选 $\varepsilon$ 足够小，比值至多为 $1/2$。可见比较对全部更小水平同时有效，并且趋于完全相关时两边趋零的公因子 $L_i$ 已经约去。对秩 1 的组用 [1074](1074-ray-entry.md) 的等号情形。最后把所有成员的期望份额相加即得结论。

若组内允许任意小的相关绝对值，以上常数没有统一控制。尤其 $c$ 趋于零时 $q-p$ 也趋零，不能通过直接取极限推得无条件版本。
