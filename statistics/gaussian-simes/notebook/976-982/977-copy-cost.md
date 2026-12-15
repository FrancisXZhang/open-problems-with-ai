# 977　跨过两道门槛的总概率小于 0.107 倍的尺度

2026-12-15。计算机辅助证明草稿，待独立复核。沿用 [976](976-copy-comparison.md) 的符号，$L=\sigma z\le L_0=0.11$。本篇证明
$$
  \Pr(p_Y\le v,\ p_X>d)+\Pr(p_Y\le u,\ p_X>v)
                              \le0.107\,t L . \tag{1}
$$

## 1　强制入选后多出的项数

令 $T=d/t,\ K=T-3$。有
$$
                               \mathbb E K^2<1.3 . \tag{2}
$$
对任意外部标签 $i$，删去它所在的组 $B_i$，写 $V_i=T_{I\setminus B_i}(6)$。若 $i$ 在 $T$ 对应的最大集合中，则 $p_i\le tV_i,\ K\le V_i-3$，因为去掉的成员至多三项。由 $p_i$ 与 $V_i$ 独立，
$$
     \mathbb E K^2\le t\sum_{i\in I}\mathbb E[V_i(V_i-3)].
$$
在 [961 第 1 节](../961-967/961-forced-moments.md) 置 $p=1/20$，强制六项，得到
$$
     \mathbb E K^2\le p\left(
      \frac{36}{(1-p)^2}+\frac{54p}{(1-p)^3}
                    +\frac{9p(1+2p)}{(1-p)^4}-18\right)<1.3 .
$$
这里负项用 $\mathbb E V_i\ge6$，且 $t|I|\le p$。

## 2　固定外部门槛

给定外部全部 p 值。考虑 $(l,w)=(v,d)$ 或 $(u,v)$，相应地令 $j=1,2$。设
$$
 x=z_l,\qquad y_0=z_w,\qquad
 H=(hx-y_0)/\sigma,\qquad
 M(H)=\int_H^\infty\bar\Phi(s)\,ds=\phi(H)-H\bar\Phi(H).
$$
由整体翻号对称性和 $X\mid Y=s\sim N(hs,\sigma^2)$，
$$
 \Pr(p_Y\le l,\ p_X>w\mid p_I)
 \le \int_x^\infty g(s)\bar\Phi((hs-y_0)/\sigma)\,ds
 \le \frac{\sigma}{h}l\lambda(x) M(H).
$$
后一步使用 $g$ 在正半轴递减。

由 $\lambda$ 递增，$x-y_0\ge\log(w/l)/\lambda(x)$。又 $w-l\ge t,\ l\le (T-j)t$，所以
$$
 H\ge\frac{\log(1+1/(T-j))}{\sigma\lambda(x)}
                           -\frac{\sigma x}{1+h} .
$$
下表列出 $\lambda(x)/z\le B_j,\ x/((1+h)z)\le C_j$ 的取值。

| $j$ | $x$ 的上界 | $B_j$ | $C_j$ |
| --- | --- | --- | --- |
| 1 | $y=z_{2t}$ | 1.33 | 0.56 |
| 2 | $b=z_t$ | 1.50 | 0.64 |

事实上 $x/z\le\sqrt{1+2\log q/a^2}$，两行的 $q$ 分别为 $3/2$ 和 $3$。用 $\lambda(s)\ge s$ 积分即可。再由正态上尾条件方差 $1+x\lambda(x)-\lambda(x)^2>0$ 得 $\lambda(x)<(x+\sqrt{x^2+4})/2$。这也说明表中上界对任意 $z\ge a$ 一致成立。

## 3　只剩项数的整数函数

由于 $M$ 递减，取 $L=L_0$ 放宽 $H$ 的下界，两项概率之和在条件下不超过 $tL\,B(T)$，其中
$$
 B(T)=\sum_{j=1}^2
       \frac{(T-j)B_j}{0.995}
       M\left(\frac{\log(1+1/(T-j))}{B_j L_0}-C_j L_0\right).
$$
[程序](../checks/check_near_copy.py)用 144 位 Arb 核验 $B(3)<0.003$，且 $4\le T\le50$ 的每个整数均满足 $B(T)<0.08(T-3)^2$。对 $T\ge50$，
$$
 \frac{B(T)}{T}\le\frac{2.83}{0.995}M(-0.64L_0)
           <0.08\frac{47^2}{50}\le0.08\frac{(T-3)^2}{T}.
$$
最后用 $(T-3)^2/T$ 在 $T\ge3$ 递增。取期望并用 (2)，得上界系数 $0.003+0.08\cdot1.3=0.107$，即 (1)。见[核验记录](../results/near-copy-checks.txt)。
