# 788　带有随机平移的高斯核在两个端点的比较

2026-12-15。解析证明草稿，待独立复核。这篇引理和下一篇用于 [79](../051-100/79-boundary-shares.md) 的有向边界积分，目标是得到一个不随项数、权重和显著性水平变化的星形相关条件。

## 1　两个确定参数

令 $\phi$ 为标准正态密度，$u\ge v>0$，定义
$$
 D(y)=\tfrac12\big[\phi(u-v-y)+\phi(u-v+y)
                   -\phi(u+v-y)-\phi(u+v+y)\big].
$$
则 $D(0)>0$，$D$ 偶对称。以下证明
$$
 \frac{D(y)}{D(0)}\ge e^{-1/2}(1-y^2)\qquad (u\le1), \tag{1}
$$

$$
 \frac{D(y)}{D(0)}\ge e^{-u^2/2}(1-|y|/u)_+
          -\tfrac12 e^{u^2/2}(|y|/u-1)_+\qquad (u\ge1). \tag{2}
$$
$D(y)$ 本身可以为负。以下只需考虑 $y\ge0$。

## 2　证明 (1)

对 $t$ 从 $u-v$ 到 $u+v$ 积分，$D(0)=\int t\phi(t)\,dt$。对两个平移后的密度也这样作差，得到 $D(y)/D(0)$ 是下式以 $t\phi(t)$ 为权的平均，
$$
 e^{-y^2/2}\left(\cosh(ty)-y^2\frac{\sinh(ty)}{ty}\right).
$$
零处取连续延拓。若 $y^2\le3$，括号中 $(ty)^{2n}$ 的系数为 $(1-y^2/(2n+1))/(2n)!$，对 $n\ge1$ 非负。因此平均值至少为
$e^{-y^2/2}(1-y^2)\ge e^{-1/2}(1-y^2)$。后一比较分别在 $y\le1$ 和 $y\ge1$ 上成立。

若 $y^2\ge3$，用矩形上的二阶差分恒等式
$$
 D(y)=-\tfrac12\int_{-u}^{u}\!\int_{-v}^{v}
                           \phi''(y+a+b)\,db\,da .
$$
有 $\sup\phi''=2 e^{-3/2}\phi(0)$，且
$$
 D(0)=2\phi(0)e^{-(u^2+v^2)/2}\sinh(uv)\ge 2\phi(0)e^{-1}uv
$$
因 $v\le u\le1$。故 $D(y)/D(0)\ge-2e^{-1/2}\ge e^{-1/2}(1-y^2)$。

## 3　证明 (2)

若 $0\le y\le u$，直接写成
$$
 \frac{D(y)}{D(0)}
 =e^{-y^2/2}\cosh((u-v)y)
   \frac{1-e^{-2uv}\cosh((u+v)y)/\cosh((u-v)y)}
        {1-e^{-2uv}} .
$$
两个双曲余弦之比至多 $e^{2vy}$。利用 $x\mapsto 1-e^{-2vx}$ 在 $[0,u]$ 上凹且在零点取零，最后的分式至少为 $1-y/u$。这给出第一项。

若 $y>u$，改写为
$$
 \frac{D(y)}{D(0)}
 =\tfrac12 e^{uy-y^2/2}\frac{\sinh(v(u-y))}{\sinh(vu)}
  +\tfrac12 e^{-uy-y^2/2}\frac{\sinh(v(u+y))}{\sinh(vu)}.
$$
第二项非负。对 $a>0$，有 $0\le (\log(\sinh a/a))'=\coth a-1/a\le1$。下界由 $\tanh a\le a$，上界由 $e^{2a}-1\ge2a$。所以
$$
 \frac{\sinh(v(y-u))}{\sinh(vu)}
 \le (y/u-1)\exp(v(y-2u)_+).
$$
又 $v(y-2u)_+\le(y-u)^2/2$，对 $y>2u$ 用 $v\le u$ 后配方即可。于是第一项绝对值至多 $\tfrac12 e^{u^2/2}(y/u-1)$。这就证明 (2)，实际上该式对所有 $u\ge v>0$ 有效。
