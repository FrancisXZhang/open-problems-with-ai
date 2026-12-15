# 971　第一类全正三元组的两个方向

2026-12-15。解析证明草稿，待独立复核。采用 [968](968-large-density.md) 的 $1/2\le r\le h\le R\le0.995$。本组经调号后可取三条相关为 $h\ge s\ge b>0$，且每条都不小于另两条的乘积。因此 $b\ge hs$。按 [933 第 3 节](../930-935/933-mixed-negative.md)，每条边的每个方向在对第三项的两种符号求和后逐点非负。

## 1　保留一部分正贡献

对最大边，第三项的条件均值系数及方差为
$$
 c=(s-hb)/(1-h^2)\ge e=(b-hs)/(1-h^2)\ge0,\qquad
 \tau^2=\Delta/(1-h^2),\quad \Delta=1-h^2-s^2-b^2+2hsb .
$$
记 $\gamma=c+e=(s+b)/(1+h)\le1$。两边固定为 $x,\pm l$ 时，第三项绝对值 $w$ 的密度正比于
$$
     \exp[-(cx\pm e l)^2/(2\tau^2)]
                         \cosh((cx\pm e l)w/\tau^2),
$$
略去的因子与符号无关。因 $c,e\ge0$，负端点的双曲余弦因子不大于正端点的。将两密度各乘 [968](968-large-density.md) 的 $f_-, f_+$，前者与后者之比至多
$$
      \exp[-2(h-sb)xl/\Delta] .
$$
这里 $h/(1-h^2)-ce/\tau^2=(h-sb)/\Delta$。与 [963 第 4 节](../961-967/963-triple-gains.md) 同样，
$$
 \frac{(h-sb)(1-h^2)}{h\Delta}
   \ge\frac{(1-sb/h)(1+h)}{1+h-2sb}
   \ge\frac{1+h}{1+2h}>\frac23 .
$$
因此对任一非负权函数 $J_l$，由 $1-e^{-2v/3}\ge(2/3)(1-e^{-v})$，在 [969 式 (1)](969-large-loss.md) 左侧可以保留 $\tfrac23(f_+-f_-)M_+$。交换 $c,e$ 也成立。本类不扣除任何损失。

## 2　两个条件概率

同样在 $E_0$ 上对两个方向使用相同的 $p$。取
$$
         \mu_z=\gamma z+c\delta_z,\qquad \mu_y=\gamma y+e\delta_y .
$$
二者都非负。因为 $c\ge e,\ \delta_z\ge\delta_y$，
$$
          \mu_y-\mu_z\le\gamma(y-z)<0.2 .
$$
若 $\mu_z\ge\mu_y$，有 $T_z+C_y\ge1$。否则，两正态密度的交点在均值中点，任一事件上两概率之差不超过
$1-2\bar\Phi((\mu_y-\mu_z)/(2\tau))$。对 $(-z,z)$ 使用这个结论即可。

有 $s^2+b^2-2hsb\le2h^2(1-h)$，因为固定 $s$ 后该式在 $hs\le b\le s$ 递增，且 $s\le h$。所以
$$
 \tau^2\ge 1-\frac{2h^2}{1+h}\ge\frac{(1-R)(1+2R)}{1+R}=:\tau_R^2 .
$$
因此两个情形对全部 $p$ 都给出
$$
                       T_z+C_y\ge 2\bar\Phi(0.1/\tau_R).
$$
按 [970](970-large-pairing.md) 的同一尺度，增益除以 $t\mathcal B$ 后的下界可取
$$
 G_*=0.675 E(r)\,\tfrac23\,2\bar\Phi(0.1/\tau_R)
            \int_0^1\min\{\tfrac54w_y(p),w_z(p)\}\Psi_{r,R}(p)\,dp . \tag{1}
$$
见 [972](972-large-checks.md) 的核验。
