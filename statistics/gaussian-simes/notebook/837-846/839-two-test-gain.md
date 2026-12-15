# 839　极小水平下，两项自身的合并余量

2026-12-15。解析证明草稿，待独立复核。采用 [837](837-pair-decision.md) 的双侧 p 值与质量。只检验 $Z_+,Z_-$ 两项，不改变它们的质量。相应的总水平为 $p=t_++t_-$。设
$$
 a=z_p\ge1,\qquad 0<s\le1/10,\qquad
 \rho=1-2s^2,\qquad \sigma=\sqrt{1-\rho^2}=2s\sqrt{1-s^2}.
$$
记这两项的拒绝概率为 $F_2$，则任意质量比例均有
$$
 \boxed{\qquad p-F_2\ge
 \frac{\alpha w s}{4000(1+a)^2}\,e^{-4s^2a^2} .\qquad} \tag{1}
$$
这个指数只含 $s^2 a^2$，可以同 [840](840-pair-isolation.md) 的外部误差比较。

## 1　将不等质量化为等质量

记 $J(u)=\Pr(p_+\le u,p_-\le p)$。由对称性，
$$
 p-F_2=J(t_+)+J(t_-)-J(p).
$$
确实拒绝事件是两项同时达到 $p$，再加上一项达到自己的单独门槛且另一项没有达到 $p$ 的两个互斥部分。对 $0<u\le p$，
$$
 J'(u)=f(z_u),\qquad
 f(x)=\Pr(|\rho x+\sigma N|\ge a),\quad N\sim N(0,1).
$$
$f$ 在正半轴不减，故 $J$ 凹。于是 $J(t)+J(p-t)-J(p)$ 关于 $t$ 凹、关于 $p/2$ 对称，并在零点为零。取弦得
$$
 p-F_2\ge\frac{2\alpha w}{p}\,[2J(p/2)-J(p)] .\tag{2}
$$

## 2　保留正态门槛旁的一小段

令 $h=\min(s,1/(1+a))/10$。由 $g(v)/G(v)\le v+1$，
$$
 \log\frac{G(a)}{G(a+2h)}\le 2h(a+2h+1)<1/2 ,
 \qquad G(a+2h)>p/2 .
$$
在积分
$$
 2J(p/2)-J(p)=\int_{p/2}^p [J'(v-p/2)-J'(v)]\,dv
$$
中，被积函数非负。只取 $G(a+h)\le v\le p$，则 $z_v\le a+h$ 且 $z_{v-p/2}\ge a+2h$。这段长度至少为 $h g(a+h)\ge hp/2$，因为 $g(x)\ge xG(x)$。

在 $a+h\le x\le a+2h$，
$$
 f'(x)=\frac{\rho}{\sigma}\phi\left(\frac{a-\rho x}{\sigma}\right)
                (1-e^{-2a\rho x/\sigma^2})
 \ge \frac{1}{40s} e^{-4s^2a^2}.
$$
这里 $\rho\ge 9/10$，$s\le\sigma\le2s$，括号至少为 $1/2$，且
$|a-\rho x|/\sigma\le 2sa+1/5$。用 $(2sa+1/5)^2/2\le4s^2a^2+1/25$ 即得所列常数。因此
$$
 2J(p/2)-J(p)\ge\frac{ph^2}{80s}e^{-4s^2a^2}.
$$
代入 (2) 并用 $h\ge s/(10(1+a))$，得到 (1)。
